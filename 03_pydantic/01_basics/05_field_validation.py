from pydantic import BaseModel, field_validator, model_validator


class User(BaseModel):
    username: str

    @field_validator("username")
    def username_length(cls, value: str):
        if len(value) < 4:
            raise ValueError("Username must be at least 4 characters")

        return value


class SignupDate(BaseModel):
    password: str
    confirm_password: str

    @model_validator(mode="after")
    def password_match(self):
        if self.password != self.confirm_password:
            raise ValueError("Password do not match")

        return self
