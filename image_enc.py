import random
from PIL import Image,ImageTk
import customtkinter as ct 

window = ct.CTk()
window.title("Image enc & dec tool")

ct.set_appearance_mode("Dark")

first_frame = ct.CTkFrame(master=window, border_color="darkgreen", border_width=1, width=900, height=400)
first_frame.pack(pady = 50)

second_frame = ct.CTkFrame(master = window, border_color="darkgreen", border_width=1, width= 400, height = 300,)
second_frame.place(relx = 0.2, rely = 0.6)

third_frame = ct.CTkFrame(master= window, width= 400, height = 300, border_color= "darkgreen", border_width= 1)
third_frame.place(relx = 0.6, rely = 0.6)

global_path = None

def upload_img():
    label_path = ct.CTkLabel(master= first_frame, text= "", text_color = "green",)
    label_path.place(relx = 0.3, rely = 0.4)
    global global_path
    img_path = ct.filedialog.askopenfilename()
    label_path = ct.CTkLabel(master= first_frame, text= img_path, text_color = "green",)
    label_path.place(relx = 0.3, rely = 0.4)
    global_path = img_path 


upload_image = ct.CTkButton(master= first_frame, text="Upload image", command=upload_img, hover_color="green" )
upload_image.place(relx = 0.8, rely = 0.4)


def eny_img(image_path):
    
    if image_path != None:
        try:
            user_img = Image.open(image_path)
            resize_img = user_img.resize((500,
            400))
            uimage = ImageTk.PhotoImage(resize_img)
            image_label = ct.CTkLabel(second_frame, image = uimage,)
            image_label.place(relx = 0.0, rely = 0.0 )
            

            size_info = user_img.size

            img_mode = user_img.mode
           
            data = user_img.getdata()
            iterable_data = list(data)
            random.shuffle(iterable_data)
        
            new_img = Image.new(img_mode,size_info)
            
            new_img.putdata(iterable_data)
            
            result_img = new_img.resize((500,400))
            show_img = ImageTk.PhotoImage(result_img)
            enc_image = ct.CTkLabel(master= third_frame, image= show_img,)
            enc_image.place(relx = 0.0, rely = 0.0)
    

        except:
            notification = ct.CTkLabel(master = window, text="Please insert correct path", text_color= "green",)
            notification.pack()
    
    else: 
        notification = ct.CTkLabel(master = window, text="Please insert path", text_color= "green",)
        notification.pack()

def dec_img(image_path):

    if image_path != None:
        try:
            user_img = Image.open(image_path)
            resize_img = user_img.resize((500,400))
            uimage = ImageTk.PhotoImage(resize_img)
            image_label = ct.CTkLabel(second_frame, image = uimage)
            image_label.image = uimage
            image_label.place(relx = 0.0, rely = 0.0 )
            dec_image_label = ct.CTkLabel(master= third_frame, image = uimage)
            dec_image_label.image = uimage
            dec_image_label.place(relx = 0.0, rely = 0.0)
        except:
            notification = ct.CTkLabel(master = window, text="Please insert correct path", text_color= "green")
            notification.pack()
    else:
        notification = ct.CTkLabel(master = window, text="Please insert path", text_color= "green",)
        notification.place(relx = 0.5,rely = 0.5)
    
encrypt_button = ct.CTkButton(master = first_frame, text= "Encrypt", hover_color = "green", command = lambda: eny_img(global_path))
encrypt_button.place(relx = 0.3, rely = 0.7,)

decrypt_button = ct.CTkButton(master = first_frame, text= "Decrypt",hover_color="green", command = lambda: dec_img(global_path))
decrypt_button.place(relx = 0.6, rely = 0.7,)

label = ct.CTkLabel(master = first_frame, text = "IMAGE ENCRYPTION AND DECRYPTION TOOL", text_color="green", font=("arial", 20))
label.place(relx = 0.3, rely = 0.1)

path_text = ct.CTkLabel(master= first_frame, text=" IMAGE PATH", text_color= "green")
path_text.place(relx = 0.2, rely = 0.4)

window.mainloop()











