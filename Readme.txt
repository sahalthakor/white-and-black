How to Run the Django Image Converter Application
1. Install Required Tools
  	 - Install Python (3.10 or later).
   	 - Install Django and Pillow libraries using:
   	    pip install django pillow

	2. Open the Project Folder
   	Navigate to the folder that contains manage.py, for example:
     	cd django_bw/myproject

	3. Run Database Migrations
     	python manage.py makemigrations
     	python manage.py migrate

	4. Start the Django Development Server
     	python manage.py runserver

	5. Open in Browser
   	Visit http://127.0.0.1:8000/ in your web browser.
   	- The Home Page will appear with options to Upload Image or View Gallery.
   	- After uploading, the image is automatically converted to Black & White and stored in the 	database.
   	- The Gallery page lists all images with options to download or delete.

	6. Stop the Server
   	Press Ctrl + C in the terminal when finished.
