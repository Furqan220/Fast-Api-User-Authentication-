import jwt
import time
from decouple import config

JWT_SECRET = config("JWT_SECRET")
JWT_ALGORITHM = config("JWT_ALGORITHM")


class AuthHandler(object):

    @staticmethod
    def sign_jwt(user_id: int) -> str:
        payload = {"user_id": user_id, "expires": time.time() + 900}
        token = jwt.encode(
            payload=payload, key=JWT_SECRET, algorithm=str(JWT_ALGORITHM)
        )
        return token

    @staticmethod
    def decode_token(token: str) -> dict | None:
        try:
            decoded_token = jwt.decode(
                jwt=token, key=JWT_SECRET, algorithms=str(JWT_ALGORITHM)
            )
            print(decoded_token)
            return decoded_token if decoded_token["expires"] >= time.time() else None
        except Exception as error:
            print(error)
            print("Unable to decode token")
            return None
