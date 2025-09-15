from PIL import Image


def gif_make( file_list, duration_step=500, output_file="output_file.gif"):
    image_files = ["frame1.png", "frame2.png", "frame3.png"]

    frames = [Image.open(image) for image in image_files]

    output_path = output_file
    frames[0].save(
        output_path,
        save_all=True,           
        append_images=frames[1:],  
        duration=duration_step,            
        loop=0                   # Numero di loop (0 per loop infinito)  # loop = 1 ( una sola volta )
    )

    print(f"GIF salvata in {output_path}")
    
# tutti i grafici, basta spezzettarli