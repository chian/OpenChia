"""Tests for the interrupt system.

Run with: python -m pytest tests/test_interrupt.py -v
"""

import threading
import time
import pytest


# ---------------------------------------------------------------------------
# Unit tests: shared interrupt module
# ---------------------------------------------------------------------------

class TestInterruptModule:
    """Tests for tools/interrupt.py"""

    def test_set_and_check(self):
        from tools.interrupt import set_interrupt, is_interrupted
        set_interrupt(False)
        assert not is_interrupted()

        set_interrupt(True)
        assert is_interrupted()

        set_interrupt(False)
        assert not is_interrupted()

    def test_is_thread_interrupted_checks_target_tid_not_caller(self):
        from tools.interrupt import (
            set_interrupt, is_interrupted, is_thread_interrupted, _interrupted_threads, _lock,
        )
        with _lock:
            _interrupted_threads.clear()
        other_tid = threading.get_ident() + 1
        set_interrupt(True, thread_id=other_tid)
        assert not is_interrupted()
        assert is_thread_interrupted(other_tid)
        assert is_thread_interrupted(None) is False
        set_interrupt(False, thread_id=other_tid)
        assert not is_thread_interrupted(other_tid)


    def test_clear_current_thread_interrupt_leaves_other_threads(self):
        """clear_current_thread_interrupt only touches the calling thread."""
        from tools.interrupt import (
            set_interrupt, is_interrupted, clear_current_thread_interrupt,
            _interrupted_threads, _lock,
        )
        with _lock:
            _interrupted_threads.clear()
        other_tid = threading.get_ident() + 1  # an ident that isn't us
        set_interrupt(True, thread_id=other_tid)
        set_interrupt(True)  # current thread
        assert is_interrupted()

        clear_current_thread_interrupt()

        assert not is_interrupted()  # ours cleared
        with _lock:
            assert other_tid in _interrupted_threads  # other thread untouched
            _interrupted_threads.discard(other_tid)

    def test_run_if_not_interrupted_skips_callback_when_already_interrupted(self):
        from tools.interrupt import run_if_not_interrupted, set_interrupt

        callbacks = []
        set_interrupt(True)
        try:
            assert run_if_not_interrupted(lambda: callbacks.append("claimed")) is False
        finally:
            set_interrupt(False)

        assert callbacks == []

    @pytest.mark.parametrize("callback_should_fail", [False, True])
    def test_run_if_not_interrupted_orders_callback_before_concurrent_interrupt(
        self, callback_should_fail, monkeypatch
    ):
        import tools.interrupt as interrupt

        class CallbackFailure(Exception):
            pass

        original_lock = interrupt._lock
        attempting_interrupt_lock = threading.Event()
        interrupt_published = threading.Event()
        publisher_lock_contention = []
        callback_observations = []
        setters = []
        setter_tids = []

        class ObservedLock:
            def __enter__(self):
                if (
                    threading.current_thread() in setters
                    and not attempting_interrupt_lock.is_set()
                ):
                    acquired = original_lock.acquire(blocking=False)
                    publisher_lock_contention.append(not acquired)
                    attempting_interrupt_lock.set()
                    if acquired:
                        return self
                original_lock.acquire()
                return self

            def __exit__(self, exc_type, exc_value, traceback):
                original_lock.release()

        interrupt.set_interrupt(False)
        with original_lock:
            baseline = (
                set(interrupt._interrupted_threads),
                dict(interrupt._interrupt_reasons),
            )
        monkeypatch.setattr(interrupt, "_lock", ObservedLock())

        def publish_interrupt():
            setter_tids.append(threading.get_ident())
            try:
                interrupt.set_interrupt(True)
                interrupt_published.set()
            finally:
                interrupt.set_interrupt(False)

        def callback():
            setter = threading.Thread(target=publish_interrupt)
            setters.append(setter)
            setter.start()
            assert attempting_interrupt_lock.wait(5)
            assert publisher_lock_contention == [True]
            callback_observations.append(interrupt_published.is_set())
            if callback_should_fail:
                raise CallbackFailure

        try:
            if callback_should_fail:
                with pytest.raises(CallbackFailure):
                    interrupt.run_if_not_interrupted(callback)
            else:
                assert interrupt.run_if_not_interrupted(callback) is True
            assert interrupt_published.wait(5)
        finally:
            for setter in setters:
                if setter.ident is not None:
                    setter.join(timeout=5)
            interrupt.set_interrupt(False)

        assert setters
        assert all(not setter.is_alive() for setter in setters)
        assert setter_tids
        assert callback_observations == [False]
        assert interrupt_published.is_set()
        with original_lock:
            final_state = (
                set(interrupt._interrupted_threads),
                dict(interrupt._interrupt_reasons),
            )
        assert final_state == baseline
        assert all(setter_tid not in final_state[0] for setter_tid in setter_tids)
        assert all(setter_tid not in final_state[1] for setter_tid in setter_tids)


# ---------------------------------------------------------------------------
# Unit tests: pre-tool interrupt check
# ---------------------------------------------------------------------------


        # No actual tool handlers should have been called
        # (handle_function_call should NOT have been invoked)


# ---------------------------------------------------------------------------
# Integration tests (require local terminal)
# ---------------------------------------------------------------------------

class TestSIGKILLEscalation:
    """Test that SIGTERM-resistant processes get SIGKILL'd."""

    @pytest.mark.skipif(
        not __import__("shutil").which("bash"),
        reason="Requires bash"
    )
    @pytest.mark.platforms("posix")
    def test_sigterm_trap_killed_within_2s(self, tmp_path):
        """A process that traps SIGTERM should be SIGKILL'd after 1s grace."""
        from tools.interrupt import set_interrupt
        from tools.environments.local import LocalEnvironment

        set_interrupt(False)
        env = LocalEnvironment(cwd=str(tmp_path), timeout=30)

        # Start execution in a thread, interrupt after 0.5s
        result_holder = {"value": None}

        def _run():
            result_holder["value"] = env.execute(
                "trap '' TERM; sleep 60",
                timeout=30,
            )

        t = threading.Thread(target=_run)
        t.start()

        time.sleep(0.5)
        set_interrupt(True, thread_id=t.ident)

        t.join(timeout=5)
        set_interrupt(False, thread_id=t.ident)

        assert result_holder["value"] is not None
        assert result_holder["value"]["returncode"] == 130
        assert "interrupted" in result_holder["value"]["output"].lower()
