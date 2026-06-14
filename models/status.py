#========= MEMBERSHIP_STATUS =========


from enum import Enum



class MembershipStatus(Enum):


    ACTIVE = "active"
    EXPIRED = "expired"
    SUSPENDED = "suspended"
    BLACKED_LIST = "blacked_list"



class AccountStatus(Enum):


    ACTIVE = "active"
    LOCKED = "locked"
    BLOCKED = "blocked"
    DISABLED = "disabled"