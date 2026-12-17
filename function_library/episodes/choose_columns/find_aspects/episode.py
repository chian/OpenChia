from function_library.clock.clock import now
from function_library.model_asking.model_asking import ask_model
from function_library.web_reading.web_reading import read_page, search_web

TOOLS = {"ask_model": ask_model, "now": now, "search_web": search_web, "read_page": read_page}
