import random

c_drive = [
    "C drive khul gaya hai sir",
    "khol raaha hu sir c drive"
]

d_drive = [
    "D drive khul gaya hai sir, aur kuch",
    "khol raaha hu sir D drive"
]

desktop = [
    "Desktop khol raha hu sir",
    "Done sir ye raha aapka desktop",
    "aap desktop par hai sir"
]

done_reply=[
    "I just done it",
    "Working on it",
    "done sir.."
]

intro=[
    "I am ultron a smart assistent that can handles your work",
    "The super intelligence ultron",
    "I am ultron , i am for your help and assistent"
]

def get_c():
    return random.choice(c_drive)

def get_d():
    return random.choice(d_drive)

def get_desktop():
    return random.choice(desktop)

def done():
    return random.choice(done_reply)

def intro():
    return random.choice(intro)
