def reduce():
    pic = makePicture(pickAFile())
    pic2 = makePicture(pickAFile())
    
    width = getWidth(pic)
    height = getHeight(pic)
    
    targetX = 200
    
    for x in range(0,width,2):
        targetY = 90
        for y in range(0,height,2):
            pixel = getPixel(pic,x,y)
            color = getColor(pixel)
            pixel2 = getPixel(pic2,targetX,targetY)
            setColor(pixel2,color)
            targetY = targetY+1
        targetX = targetX+1
              
    show(pic2)

reduce
