
def snake_to_camel(text: str) -> str:
    parts = text.split("_")
    i = 1
    while i < len(parts):
        parts[i] = parts[i].capitalize()
        i += 1
    result = "".join(parts)
    return result

text = "hello_python"
print(snake_to_camel(text))
text = "my_variable_name"
print(snake_to_camel(text))
text = "python"
print(snake_to_camel(text))
text = "a_b_c_d"
print(snake_to_camel(text))
