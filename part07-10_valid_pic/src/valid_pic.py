# Write your solution here
from datetime import datetime
def is_it_valid(pic: str):
    date_part = pic[:6]
    century_marker = pic[6]
    personal_identifier = pic[7:10]
    control_character = pic[10]
    
    day_part = date_part[:2]
    month_part = date_part[2:4]
    year_part = date_part[4:]

    if len(pic) != 11:
        return False

    century_markers = {"+": "18", "-": "19", "A": "20"}
    if century_marker in century_markers:
        year_part = century_markers[century_marker] + year_part
        try:
            if datetime(int(year_part), int(month_part), int(day_part)):
                if control_character == calc_control_char(date_part, personal_identifier):
                    return True
        except:
            return False
     
    return False
                

def calc_control_char(date_part, personal_identifier):
    string = "0123456789ABCDEFHJKLMNPRSTUVWXY"
    num = int(date_part + personal_identifier)
    index = num %  31
    control_char = string[index]
    return control_char


if __name__ == "__main__":
    print(is_it_valid("310423A9877"))