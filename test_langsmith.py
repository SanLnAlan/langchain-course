from dotenv import load_dotenv
load_dotenv()

from langsmith import Client

client = Client()

try:
    projects = list(client.list_projects())

    print("Conexión con LangSmith: OK")
    print("Proyectos disponibles:")

    for project in projects:
        print(f"- {project.name}")

except Exception as e:
    print("Error conectando con LangSmith:")
    print(type(e).__name__, str(e))
