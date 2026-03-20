import re
import pandas as pd 

def preprocessor(data):
        
    pattern = r"\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}[\u202F]?[ap]m\s-\s"
    
    message = re.split(pattern,data)[1:]
    dates = re.findall(pattern,data)
    df = pd.DataFrame({"message_date": dates, "message": message})

    # Replace narrow no-break space with normal space
    df["message_date"] = df["message_date"].str.replace('\u202F', ' ')

    # Convert message_date to datetime: 2-digit year, 12-hour format with am/pm
    df["message_date"] = pd.to_datetime(df["message_date"], format="%d/%m/%y, %I:%M %p - ")
    # seperate users and message

    user=[]
    user_message=[]
    for message in df["message"]:
        entry = re.split(r'([\w\W]+?):\s', message)
        if entry[1:]: # if user name exist
            user.append(entry[1])
            user_message.append(entry[2])
        else:
            user.append('group_notification')
            user_message.append(entry[0])

    df['user'] = user
    df['message']=user_message
    df["year"]=df['message_date'].dt.year
    df["month"] = df["message_date"].dt.month_name()
    df['day_date'] =df["message_date"].dt.day
    df["hour"] = df["message_date"].dt.hour
    df["minute"] = df["message_date"].dt.minute
    df['month_num'] = df['message_date'].dt.month
    df['only_date'] = df['message_date'].dt.date
    df["day_name"] = df['message_date'].dt.day_name()
    


    period = []
    for hour in df[['day_name', 'hour']]['hour']:
        if hour == 23:
            period.append(str(hour) + "-" + str('00'))
        elif hour == 0 or hour == 00:
            period.append(str('00') + "-" + str(hour + 1))
        else:
            period.append(str(hour) + "-" + str(hour + 1))

    df['period'] = period

    
    return df