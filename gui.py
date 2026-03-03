from tkinter import *
from chat import get_response, bot_name   

class SimpleChatApp:
    def __init__(self):
        # Create main window
        self.window = Tk()
        self.window.title("SMART AI Chatbot")
        self.window.geometry("400x500")   # Fixed size

        # Chat history area
        self.text_area = Text(self.window, wrap=WORD)
        self.text_area.pack(expand=True, fill=BOTH)

        # Entry box for user message
        self.entry = Entry(self.window)
        self.entry.pack(fill=X, padx=5, pady=5)
        self.entry.bind("<Return>", self.send_message)  # Press Enter to send

        # Send button
        send_button = Button(self.window, text="Send", command=lambda: self.send_message(None))
        send_button.pack(pady=5)


    def send_message(self, event):
        msg = self.entry.get()
        if msg.strip() == "":
            return
        
        if msg.lower() in ['exit' , 'quit']:
            self.text_area.insert(END, f"{bot_name}: {"Bye , sir have a great day!"}\n\n")
            # Delay closing by 2 seconds (2000 ms)
            self.window.after(2000, self.window.destroy)

            return

        # Show user message
        self.text_area.insert(END, f"You: {msg}\n")

        # Clear entry box
        self.entry.delete(0, END)

        # Get bot response
        response = get_response(msg)
        self.text_area.insert(END, f"{bot_name}: {response}\n\n")

        # Auto-scroll to bottom
        self.text_area.see(END)

    def run(self):
        self.window.mainloop()

# Run the app
if __name__ == "__main__":
    app = SimpleChatApp()
    app.run()