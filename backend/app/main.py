
import cv2 as cv
#def main():
#    print("Hello from ai-face-recognition-system!")


#if __name__ == "__main__":
   # main()


cam = cv.VideoCapture(0)

# to check if webcam opened correctly
if not cam.isOpened():
    print("Error: Could not open the camera")
    exit()

while True:
    # capture frame by frame
    ret, frame = cam.read()

    #if the frame was not retrieved properly, break the loop
    if not ret:
        print("Error: Can't retrieve the frame. Exiting....")
        break

    # Displaying the resulting frame in a window
    cv.imshow('Live Camera Feed', frame)

    # Break the Loop if the 'q' key is pressed 
    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv.destroyAllWindows()