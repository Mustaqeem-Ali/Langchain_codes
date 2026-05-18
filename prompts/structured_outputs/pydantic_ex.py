from typing import Optional

from pydantic import BaseModel,EmailStr,Field

from structured_outputs import pydantic


class User(BaseModel):
    id : int
    name : str
    email : Optional[EmailStr] = None
    phone : Optional[str] = None
    marks : Optional[int] = Field(ge=0, le=100, default=35,description="Marks should be between 0 and 100")
    
new_user = {'id':1,'name':'john Wick', 'email':'john.wickexample.com', 'phone':'123-456-7890'}

user = User(**new_user)
print(user)