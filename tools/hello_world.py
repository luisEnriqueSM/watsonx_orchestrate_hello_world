from ibm_watsonx_orchestrate.agent_builder.tools import tool

@tool(name="say_hello", display_name="Say Hello", description="Devuelve un simple saludo")
def say_hello(name: str) -> str:
    """Saluda por nombre.

    Args:
        name (str): Nombre a saludar.
    Returns:
        str: Mensaje de saludo.
    """
    return f"¡Hola bro {name}! Bienvenido a la tool de Python"