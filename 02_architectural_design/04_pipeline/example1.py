import string


# Step 1: Convert text to uppercase
def to_uppercase(text: str) -> str:
    return text.upper()


# Step 2: Remove punctuation
def remove_punctuation(text: str) -> str:
    return text.translate(str.maketrans("", "", string.punctuation))


# Step 3: Count the frequency of each word
def count_words(text: str) -> str:
    return str(len(text.split()))


# The pipeline function to combine the individual steps
def text_processing_pipeline(text: str):
    funcs = [to_uppercase, remove_punctuation, count_words]

    result = text
    for func in funcs:
        result = func(result)

    return result


# Main function
def main() -> None:
    sample_text = "Hello, world! This is a test. Hello, again."

    processed_text = text_processing_pipeline(sample_text)

    print(f"Processed Text: {processed_text}")


# Example usage
if __name__ == "__main__":
    main()
