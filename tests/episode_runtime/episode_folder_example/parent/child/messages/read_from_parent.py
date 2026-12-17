ACCEPTS = {"number": "the number whose square root is wanted"}
REQUIRED = ("number",)


def read_from_parent(message):
    return {"number": message["given"]["number"]}
