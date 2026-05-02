import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import smtplib

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        return "Good Morning! I am Jarvis Sir. Please tell me how may I help you."
    elif hour>=12 and hour<18:
        return "Good Afternoon! I am Jarvis Sir. Please tell me how may I help you."
    else:
        return "Good Evening! I am Jarvis Sir. Please tell me how may I help you."

def sendEmail(to, content):
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls()
        server.login('youremail@gmail.com', 'your-password')
        server.sendmail('youremail@gmail.com', to, content)
        server.close()
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False

def process_command(query):
    """
    Process the user query and execute corresponding non-AI actions.
    Returns a tuple (response_message, action_taken)
    where action_taken is True if a command was matched and handled, False otherwise.
    """
    
    if 'wikipedia' in query:
        query = query.replace("wikipedia", "").strip()
        try:
            results = wikipedia.summary(query, sentences=2)
            return f"According to Wikipedia: {results}", True
        except wikipedia.exceptions.DisambiguationError as e:
            return "There are multiple results for that on Wikipedia. Please be more specific.", True
        except wikipedia.exceptions.PageError:
            return "I couldn't find anything about that on Wikipedia.", True
            
    elif 'open youtube' in query:
        webbrowser.open("youtube.com")
        return "Opening YouTube...", True

    elif 'open google' in query:
        webbrowser.open("google.com")
        return "Opening Google...", True

    elif 'open stackoverflow' in query:
        webbrowser.open("stackoverflow.com")
        return "Opening Stack Overflow...", True

    elif 'play music' in query:
        music_dir = 'D:\\Non Critical\\songs\\Favorite Songs2'
        try:
            songs = os.listdir(music_dir)
            if songs:
                os.startfile(os.path.join(music_dir, songs[0]))
                return "Playing music now...", True
            else:
                return "Your music directory is empty.", True
        except Exception as e:
            return "I could not find the music directory.", True

    elif 'the time' in query:
        strTime = datetime.datetime.now().strftime("%I:%M %p")    
        return f"Sir, the time is {strTime}.", True

    elif 'open code' in query:
        codePath = "C:\\Users\\Haris\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
        try:
            os.startfile(codePath)
            return "Opening Visual Studio Code...", True
        except Exception:
            return "I could not find the path to Visual Studio Code.", True

    elif 'email to harry' in query:
        # Since this is a web app, asking follow-up questions for email content 
        # is a bit more complex. For now, we will return a generic response.
        return "Email functionality requires an interface update to compose messages. Please implement a mail composer.", True
        
    return "", False

if __name__ == "__main__":
    # If run standalone, test the logic
    print("This is now a module for app.py. Please run app.py instead.")
