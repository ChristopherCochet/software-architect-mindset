After starting the API, you can send test requests to it (i.e. to create a user and then retrieve it). You'll find examples of such requests below (using curl). You can also use Postman or any other tool you like.

# Example of a curl request to create a user

curl -X POST -H "Content-Type: application/json" -d '{"id": "arjan", "name":"ArjanCodes"}' http://localhost:8000/user

# Retrieving the user

curl -X GET http://localhost:8000/user/arjan
