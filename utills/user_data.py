from dataclasses import dataclass
import uuid
from datetime import datetime
from typing import ClassVar

@dataclass(frozen=True)
class UserData:
    email: str
    password: str
    username: str='User.'


    _DEMO_EMAIL: ClassVar[str]='melnikova_test_27@gmail.com'
    _DEMO_PASSWORD: ClassVar[str]='Testpassword1'

    @classmethod
    def demo(cls):
        return cls(email = cls._DEMO_EMAIL, password = cls._DEMO_PASSWORD)
    
    @classmethod
    def random_user(cls, prefix:str='test_user'):
        ts = datetime.now().strftime('%Y%m%d_%H%M%S')
        uid = str(uuid.uuid4())[:6]
        email = f'{prefix}_{ts}_{uid}@gmail.com'
        password = f'Pass_{uid}!{ts[-4:]}'
        return cls(email = email, password = password)