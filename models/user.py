# ======= USER_MODEL ========


from __future__ import annotations
from datetime import datetime, date, timedelta
from uuid import UUID, uuid4
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from typing import Never


from status import MembershipStatus, AccountStatus



class User:

    def __init__(self, username: str, password: str, account_status : AccountStatus, created_at: datetime = datetime.now(), borrow_limit: int = 5, user_id: UUID = None,
                  membership_id: str = None, phone_number: int = None, email: str = None
                   ,membership_date: date = None, membership_expiry: date = None, membership_status: MembershipStatus = None,
                     is_active : bool = True, current_borrowed_count: int = 0, updated_at : datetime = None) -> None:
        if not isinstance(account_status, AccountStatus):

            raise TypeError("Account status isnt valid.")
        
        
        if membership_status is not None and not isinstance(membership_status, MembershipStatus):

            raise TypeError("Invalid membership status.")
        

        self.username = self._validate_username(username=username)
        self.account_status = account_status


        try:

            self._check_password_strength(password=password)

        except ValueError as e:

            raise ValueError(f"Password isnt strong enough: {e}")
        
        else:

            self._password_hash = self._set_password(password=password)
        

        self.created_at = created_at
        self.borrow_limit = borrow_limit
        self.user_id = user_id if user_id is not None else uuid4()
        self.membership_id = membership_id
        self.phone_number = phone_number
        self.email = self._validate_email(email=email)
        self.membership_date = membership_date
        self.membership_expiry = membership_expiry
        self.membership_status = membership_status
        self._is_active = is_active
        self.is_verified = False
        self.current_borrowed_count = current_borrowed_count
        self._updated_at = updated_at
        self.locked_until = None


    
    @property
    def password_hash(self) -> Never:

        raise AttributeError("This attribute is Read_Only.")
    
    
    @staticmethod
    def _set_password(password: str):

        ph = PasswordHasher()


        hashed = ph.hash(password)

        return hashed
    
    @staticmethod
    def _check_password_strength(password: str) -> bool:

        if len(password) < 6 or not isinstance(password, str):

            raise ValueError("Password must be a string more than 6 characters.")
        
        return True
    
    
    def verify_password(self, password: str) -> bool:

        ph = PasswordHasher()

        if not isinstance(password, str):

            raise ValueError("password must be a string.")

        try:

            ph.verify(self._password_hash, password)
            
            return True
        
        except VerifyMismatchError:

            raise VerifyMismatchError("Wrong password!")
        
    @staticmethod
    def _validate_username(username : str) -> str:

        username = username.lower().strip()

        if len(username) < 3 or len(username) > 30 or not isinstance(username, str):

            raise ValueError("Username must be between 3-30 characters.")
        
        return username
    
    @staticmethod
    def _validate_email(email: str) -> str:

        if "@" not in email or "." not in email or not isinstance(email, str):

            raise ValueError("Invalid email.")
        
        return email
    

    def can_borrow(self) -> bool:

        return (self._is_active and self.membership_status.value == "active" and self.account_status.value == "active"
                and self.is_verified and self.current_borrowed_count < self.borrow_limit)
    

    def active(self) -> None:

        self._is_active = True
        self._updated_at = datetime.now()

    def deactive(self) -> None:

        self._is_active = False
        self._updated_at = datetime.now()

    def renew_membership(self, expiry_date: date) -> None:

        self.membership_status = MembershipStatus.ACTIVE
        self.membership_expiry = expiry_date
        self._updated_at = datetime.now()


    def lock(self, minutes: int = 15) -> None:

        self.account_status = AccountStatus.LOCKED
        self.locked_until = datetime.now() + timedelta(minutes=minutes)
        self._updated_at = datetime.now()

    def unlock(self) -> None:

        self.account_status = AccountStatus.ACTIVE
        self.locked_until = None
        self._updated_at = datetime.now()

    def block(self) -> None:

        self.account_status = AccountStatus.BLOCKED
        self._updated_at = datetime.now()

    def disable(self) -> None:

        self.account_status = AccountStatus.DISABLED
        self._updated_at = datetime.now()

    def can_login(self) -> bool:

        if self.account_status == AccountStatus.LOCKED:

            return False
        
        if self.account_status == AccountStatus.DISABLED:

            return False
        
        if self.account_status == AccountStatus.LOCKED:

            if self.locked_until and datetime.now() < self.locked_until:

                return False
            
            else:

                self.unlock()

        return True

    