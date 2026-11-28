from dotenv import load_dotenv
load_dotenv()

from langsmith import traceable

@traceable(name="test-langsmith")
def test_langsmith():
    return "Tracing works!"

def main():
    result = test_langsmith()
    print(result)

if __name__ == "__main__":
    main()
