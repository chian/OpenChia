"""Typed model-call mechanics and the one transport boundary every model call crosses.

``structured_json_completion`` asks once and admits one JSON answer through the
transport installed with ``model_transport_scope``. A transport is a Responses
endpoint (``responses_transport``) or a provider's own wire format reached
through its adapter (``adapter_transport``); ``provider_transport`` makes one
from what the provider stack resolved.
"""

from .calls import structured_json_completion
from .contracts import (
    CallFailure,
    CallFailureKind,
    CallOptions,
    CallTrace,
    ResponseAdmission,
    StructuredJSONRequest,
    StructuredJSONResult,
)
from .transport import (
    ModelCallFailed,
    ModelTransport,
    ModelTransportRequest,
    ModelTransportResponse,
    NoModelTransport,
    call_model_transport,
    model_call_scope,
    model_transport_scope,
)


__all__ = [
    "CallFailure",
    "CallFailureKind",
    "CallOptions",
    "CallTrace",
    "ModelCallFailed",
    "ModelTransport",
    "ModelTransportRequest",
    "ModelTransportResponse",
    "NoModelTransport",
    "ResponseAdmission",
    "StructuredJSONRequest",
    "StructuredJSONResult",
    "call_model_transport",
    "model_call_scope",
    "model_transport_scope",
    "structured_json_completion",
]
