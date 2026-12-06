#This part was edited by Jerred Yuan
import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
from tkinter import ttk
from models import SQLModel
class Application(tk.Tk): 
    def __init__(self): 
        super().__init__() 
        self.title("UTM Campus EATS")
        self.model = SQLModel() #Sqlite model
        self.photo_path = None #set a variable to store the path of the selected photo
        self._build_widgets()

    def show_reviews(self):
        student_id = self.student_var.get()
        for row in self.review_tree.get_children():
            self.review_tree.delete(row)
        for row in self.model.get_all_reviews():
            if row[1] == student_id:
                self.review_tree.insert("", "end", iid=str(row[0]),
                                        text=row[2], values=[row[8], row[9]]
                )#populate method. Use the review ID so Update and Delete can find the original record.

    def selectreview(self, event):#method to select a review.
        selected=event.widget.selection()
        if selected:
            review_id = int(selected[0])
            student_id = self.student_var.get()
            records = self.model.get_record(review_id, student_id)
            if records:
                row = records[0]
                self.restaurant.set(row[2])
                self.rating.set(row[3])
                self.serving_speed.set(row[4])
                self.value_for_money.set(row[5])
                self.freshness.set(row[6])
                self.environment.set(row[7])
                self.comment_var.set(row[8])
                self.photo_path = row[9]

    def update_review(self):#method to update a review.
        selected = self.review_tree.selection()
        #Check if a review is selected
        if selected:
            review_id = int(selected[0])
            student_id = self.student_var.get()
            review_id,
            student_id,
            try:
                updated = self.model.update_review(
                    review_id,
                    student_id,
                    self.rating.get(),
                    self.serving_speed.get(),
                    self.value_for_money.get(),
                    self.freshness.get(),
                    self.environment.get(),
                    self.comment_var.get(),
                    self.photo_path
                )    
                    #Use Tongyuan's update review method.
                if updated == 1:
                        messagebox.showinfo("Success", "Review updated successfully.")
                        self.show_reviews()  # Refresh the review list after updating
                else:
                        messagebox.showerror("Error", "No review found to update.")
            except ValueError:
                messagebox.showerror("Error", "Invalid input. Please check your entries.")
        else:
            messagebox.showerror("Error", "Please select a review to update.")

    def delete_review(self):#method to delete a review.
        selected = self.review_tree.selection()
        if selected:
            review_id = int(selected[0])
            student_id = self.student_var.get()
            confirmed = messagebox.askyesno("Confirm Deletion", "Are you sure you want to delete this review?")#use askyesno to confirm, from lecture 9,page 39.
            if confirmed:
                deleted = self.model.delete_review(review_id, student_id)
                if deleted == 1:
                    messagebox.showinfo("Success", "Review deleted successfully.")
                    self.show_reviews()  # Refresh the review list after deletion
                else:
                    messagebox.showerror("Error", "No review found to delete.")
            else:
                messagebox.showerror("Error", "Deletion cancelled.")
        else:
            messagebox.showerror("Error", "Please select a review to delete.")# same format as update method but this is for deleting.

    def choose_photo(self):
        path = filedialog.askopenfilename(parent=self)
        if path:
            self.photo_path = path
            messagebox.showinfo("Photo", "Photo selected")#show a messagebox to confirm the selection

    def _build_widgets(self): #All the widgets are created in this method.
        tk.Label(self, text="Students Review").grid(row=0, column=0)#use grid to place the label in the first row
        self.student_var = tk.IntVar()
        self.student_var.set(1)
        student_frame = tk.Frame(self)
        student_frame.grid(row=0, column=1, sticky="w")
        tk.Radiobutton(student_frame, text="Student 1", value=1, variable=self.student_var).grid(row=0, column=0)

        tk.Label(self, text="Restaurant").grid(row=1, column=0)#Create a label for the restaurant
        self.restaurant = tk.IntVar()
        Restaurant_frame = tk.Frame(self)
        Restaurant_frame.grid(row=1, column=1, columnspan=10, sticky="w")
        for value, text in self.model.get_all_restr():#get names from sqlite database.
            tk.Radiobutton(Restaurant_frame, text=text, value=value, variable=self.restaurant).grid(row=0, column=value-1)
       
        tk.Label(self, text="TasteRating").grid(row=2, column=0)#Create a label for the rating
        self.rating = tk.IntVar()
        rating_frame = tk.Frame(self)
        rating_frame.grid(row=2, column=1, columnspan=4, sticky="w")
        for text, value in [("1", 1), ("2", 2), ("3", 3), ("4", 4), ("5", 5)]:
            tk.Radiobutton(rating_frame, text=text, value=value, variable=self.rating).grid(row=0, column=value-1)

        tk.Label(self, text="Serving Speed").grid(row=3, column=0)#Create a label for the serving speed
        self.serving_speed = tk.IntVar()
        serving_speed_frame = tk.Frame(self) 
        serving_speed_frame.grid(row=3, column=1, columnspan=4, sticky="w")
        for text, value in [("1", 1), ("2", 2), ("3", 3), ("4", 4), ("5", 5)]:
            tk.Radiobutton(serving_speed_frame, text=text, value=value, variable=self.serving_speed).grid(row=0, column=value-1)

        tk.Label(self, text="Value for Money").grid (row=4, column=0)#Create a label for the value for money
        self.value_for_money = tk.IntVar()
        value_for_money_frame = tk.Frame(self)
        value_for_money_frame.grid(row=4, column=1, columnspan=4, sticky="w")
        for text, value in [("1", 1), ("2", 2), ("3", 3), ("4", 4), ("5", 5)]:
            tk.Radiobutton(value_for_money_frame, text=text, value=value, variable=self.value_for_money).grid(row=0, column=value-1)

        tk.Label(self, text="Freshness").grid(row=5, column=0)#Create a label for the freshness
        self.freshness = tk.IntVar()
        freshness_frame = tk.Frame(self)
        freshness_frame.grid(row=5, column=1, columnspan=4, sticky="w")
        for text, value in [("1", 1), ("2", 2), ("3", 3), ("4", 4), ("5", 5)]:
            tk.Radiobutton(freshness_frame, text=text, value=value, variable=self.freshness).grid(row=0, column=value-1)

        tk.Label(self, text="Environment").grid(row=6, column=0)#Create a label for the environment
        self.environment = tk.IntVar()
        environment_frame = tk.Frame(self)
        environment_frame.grid(row=6, column=1, columnspan=4, sticky="w")
        for text, value in [("1", 1), ("2", 2), ("3", 3), ("4", 4), ("5", 5)]:
            tk.Radiobutton(environment_frame, text=text, value=value, variable=self.environment).grid(row=0, column=value-1)
# These 6 labels are using same format just like lecture 7,page 16. This will make the code shorter and easier to read rather than using 5 tk.radiobuttons for each.
        tk.Label(self, text="Comments（Optional）").grid(row=7, column=0, sticky="nw")#Create a label for the comments
        self.comment_var = tk.StringVar()
        self.comments = ttk.Entry(self, textvariable=self.comment_var)
        self.comments.grid(row=7, column=1, columnspan=4, sticky="w")

        tk.Label(self, text="Photo (Optional)").grid(row=8, column=0, sticky="w")
        tk.Button(self, text="Choose Photo", command=self.choose_photo).grid(row=8, column=1, sticky="w")

        tk.Button(self, text="Save", command=self.check_review).grid(row=8, column=9)#Create a save button

        tk.Button(self, text="My Reviews", command=self.show_reviews).grid(row=8, column=10)#Create a button to show the reviews,link to show_reviews method.
        self.review_tree = ttk.Treeview(
            self, columns=["comment", "photo"], selectmode="browse"
        )
        self.review_tree.heading("#0", text="Restaurant")
        self.review_tree.heading("comment", text="Comment")
        self.review_tree.heading("photo", text="Photo")
        self.review_tree.grid(row=9, column=0, columnspan=11, sticky="w")#create a treeview to show the reviews
        self.review_tree.bind("<<TreeviewSelect>>", self.selectreview)#link to selectreview method.

        tk.Button(self, text="Update Review", command=self.update_review).grid(row=10, column=0, sticky="w")#create a button to update the review
        tk.Button(self, text="Delete Review", command=self.delete_review).grid(row=10, column=1, sticky="w")#create a button to delete reviews.

       
    
    def check_review(self):
        restaurant = self.restaurant.get()
        if not restaurant:
            messagebox.showerror("Error", "Please select a restaurant.")
        elif not self.rating.get():
            messagebox.showerror("Missing information", "Please select a taste rating")
        elif not self.freshness.get():
            messagebox.showerror("Missing information", "Please select a freshness rating")
        elif not self.environment.get():
            messagebox.showerror("Missing information", "Please select an environment rating")
        elif not self.serving_speed.get():
            messagebox.showerror("Missing information", "Please select a serving speed rating")
        elif not self.value_for_money.get():
            messagebox.showerror("Missing information", "Please select a value for money rating")
        else:
            try:
                student = self.student_var.get()
                print(student)
                #Send the review data to the model for saving
                self.model.create_review(  
                    student,
                    restaurant,
                    self.rating.get(),
                    self.serving_speed.get(),
                    self.value_for_money.get(),
                    self.freshness.get(),
                    self.environment.get(),
                    self.comment_var.get(), 
                    self.photo_path
                )
                self.photo_path = None
                messagebox.showinfo("Success", "Review submitted successfully.")
            except ValueError:
                messagebox.showerror("Error", "Failed to submit review. Please try again.")


Application().mainloop()