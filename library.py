import os
import requests
import uuid
from urllib.parse import urlparse

def fetch_and_save_image():
    """
    Prompts the user for an image URL, downloads the image, and saves it
    to a directory called 'Fetched_Images'.
    """
    # Prompt the user for a URL
    url = input("Please enter the URL of the image you want to download: ").strip()
    
    # Define the directory to save the images
    directory_name = "Fetched_Images"
    
    # Principle of Community: Connect to the web
    print("Connecting to the community... fetching resource...")
    
    try:
        # Step 1: Create the directory if it doesn't exist
        os.makedirs(directory_name, exist_ok=True)

        # Step 2: Use requests to download the image with a stream for efficiency
        # stream=True ensures the download is handled in chunks, not all at once in memory
        response = requests.get(url, stream=True)
        
        # Step 3: Principle of Respect - Check for HTTP errors
        # This will raise an exception for 4xx or 5xx status codes
        response.raise_for_status()

        # Step 4: Extract or generate an appropriate filename
        parsed_url = urlparse(url)
        # Get the filename from the URL path
        filename = os.path.basename(parsed_url.path)
        
        # Fallback for URLs without a filename (e.g., a short URL or one ending in a slash)
        if not filename or '.' not in filename:
            # Generate a unique filename with a common image extension
            filename = f"image_{uuid.uuid4()}.jpg"
            print(f"URL did not contain a filename. Generating unique name: {filename}")
        
        # Create the full path for the saved image
        file_path = os.path.join(directory_name, filename)

        # Step 5: Save the image in binary mode ('wb')
        with open(file_path, 'wb') as file:
            # Write the content in chunks
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)

        # Success message
        print(f"Success! Image saved to: {file_path}")
        print("Principle of Sharing: The resource is now organized for later appreciation.")

    except requests.exceptions.RequestException as e:
        # Principle of Respect - Handle connection and HTTP errors gracefully
        print(f"Error fetching the image. Please check the URL and your connection.")
        print(f"Reason: {e}")
    except Exception as e:
        # Catch any other unexpected errors
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_and_save_image()