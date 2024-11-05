import datetime
import jwt


def main() -> None:
    # Sample payload data
    payload = {
        "user_id": 123,
        "email": "user@example.com",
        "exp": datetime.datetime.utcnow() + datetime.timedelta(seconds=600),
    }

    # Encoding the JWT
    encoded_jwt = jwt.encode(payload, "your-256-bit-secret", algorithm="HS256")
    print("Encoded JWT:", encoded_jwt)

    # Decoding the JWT
    decoded_jwt = jwt.decode(encoded_jwt, "your-256-bit-secret", algorithms=["HS256"])
    print("Decoded JWT:", decoded_jwt)


if __name__ == "__main__":
    main()
