import time
import datetime
import pygame

def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}")
    sound_file = "my_music.mp3"
    is_running = True  # for while loop

    while is_running:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")  # to countdown current time
        print(current_time)

        if current_time == alarm_time:
            print("WAKE UP! 🔔  (Press 'S' or 'Enter' to stop the alarm)")

            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play(3)  # (3) means play 4 times total (original + 3 repeats)

            # Keeps the program running while the alarm sound is playing
            while pygame.mixer.music.get_busy():
                # Press 'S' or 'Enter' to stop the alarm early
                user_input = input("Type 's' or press Enter to stop the alarm: ").lower().strip()
                if user_input == "s" or user_input == "":
                    pygame.mixer.music.stop()
                    print("Alarm stopped manually 🛑")
                    break
                time.sleep(0.1)  # Check 10 times per second for key press


            is_running = False  # Exit outer loop once alarm is done

        time.sleep(1)  # Check time every second


if __name__ == "__main__":
    alarm_time = input("Enter the alarm time (HH:MM:SS): ")
    set_alarm(alarm_time)
