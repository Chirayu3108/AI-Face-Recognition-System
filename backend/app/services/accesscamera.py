import cv2 as cv

'''
1. Create video capture object
2. Open camera
3. capture frame by frame
4. display result
5. break the loop if certain key pressed
'''

def createCamera():
    cam = cv.VideoCapture(0) # this will create a video capturing object

    if not cam.isOpened():
        print("Error: Couldn't access the camera")
        exit()


    while True:
        ret, frame = cam.read() # ret = this is boolean value and gives False if the frame wasn't read properly  
        # frame = actual frame data represented by a Numpy matrix array


        if not ret:
            print("Error: Can't receive frame. Exiting...")
            break

        cv.imshow('Live Camera Feed', frame)

        if cv.waitKey(1) & 0xFF == ord('q' or 'Q'): #wait key 
            print("Exiting...")
            break

    cam.release()
    cv.destroyAllWindows()