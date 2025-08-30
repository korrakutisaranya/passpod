
import pyperclip
import time
import threading

def copy_to_clipboard(text, clear_after=10):
    pyperclip.copy(text)
    print("Password copied to clipboard!")

    def clear_clipboard():
        time.sleep(clear_after)
        pyperclip.copy('')
        print("Clipboard cleared.")

    threading.Thread(target=clear_clipboard).start()
