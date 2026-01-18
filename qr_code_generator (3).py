# qr_code_generator.py
# Author: Pushya
# Organization: Biox Systems
# Date Created: January 13, 2026
# Overview: This Python program creates a QR code from a user-provided URL.
# Required Library: qrcode

import qrcode


def generate_qr_code(url: str, filename: str = "biox_qrcode.png"):
    """
    Creates a QR code from the specified URL and stores it as an image file.

    Parameters:
        url (str): The web address to be embedded in the QR code.
        filename (str): The output image file name for the QR code.

    Returns:
        str: The file path of the generated QR code image.
    """
    try:
        # Initialize the QR code object with predefined configuration settings
        qr = qrcode.QRCode(
            version=1,  # determines the overall dimensions of the QR code
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,  # pixel size of each square in the QR code
            border=4  # width of the quiet zone around the QR code
        )

        # Add the URL data to the QR code
        qr.add_data(url)
        qr.make(fit=True)

        # Create and save the QR code image
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(filename)

        print(f"QR Code generated successfully and saved as '{filename}'")
        return filename

    except Exception as e:
        print(f" An error occurred while generating the QR Code: {e}")
        return None


if __name__ == "__main__":
    print(" Biox Systems QR Code Generator")
    user_url = input("🔗 Please enter the URL to generate a QR Code: ").strip()

    if user_url:
        generate_qr_code(user_url)
    else:
        print("⚠️ URL input was empty. Please provide a valid URL.")
