print("Hi! myself physics calculator (developed for class 10th numericals)")
print("")
response1 = input("so what kind of numericals do you want to solve light related or electricity? (reply in 'light' or 'electricity' and also sorry to say that our electricity calculation facility is still under development:   ")
if response1.upper() == "LIGHT" :
    print("so you selected light !")
    response2 = input("so what you have to calculate for ? (mirror/ lens):  ")

    #  MIRROR :---
    
    if response2.lower() == "mirror" :
        print("so you selected calculation for mirrors !")
        print("give me what all terms are given amongst f,v,u,m and also convert them accordingly to the Sign Convention")
        responseQ = input("enter 1st term:  ")
        responseW = input("enter 2nd term:  ")
        responseY = input("enter the unit of the value given to you except the magnification's one (like 'm' for metres or 'cm' for centimetres):    ")
        unit="xyz"
        if responseY.lower() ==  "m":
           unit = "metre(s)"
        elif responseY.lower() == "cm":
           unit = "centimetre(s)"
        else :
           raise SystemExit("Invalid unit. Please run the program again and enter m or cm." )        
        f="f"
        u="u"
        m="m"
        v="v"

        #given: (f) and (u)
        
        if (responseQ == f and responseW == u) or (responseQ == u and responseW == f):
            f=float(input("enter the value of focal length. : "))
            u=float(input("enter the value of object distance. : "))
            term_req = input("what is the term required by you(rather than the given ones):  ")
            if term_req == v:
              v = (1/f - 1/u)**-1
              print(f"Image distance (v): {v:.2f} {unit}")
            elif term_req == m:
                m = (f/(f-u))
                print(f"Magnification (m): {m:.2f}")
            else:
                print("invalid option choosed!")      
        
        #given: (f) and (v)

        elif (responseQ == f and responseW == v) or (responseQ == v and responseW == f): 
            f=float(input("enter the value of focal length. : "))
            v=float(input("enter the value of image distance. : "))
            term_req = input("what is the term required by you(rather than the given ones): ")
            if term_req == u:
              u = (1/f - 1/v)**-1
              print(f"object distance (u): {u:.2f} {unit}")
            elif term_req == m:
               m = ((f-v)/f)
               print(f"Magnification (m): {m:.2f}")
            else:
               print("invalid option choosed!")  

        #given: (f) and (m)

        elif (responseQ == f and responseW == m) or (responseQ == m and responseW == f): 
            f=float(input("enter the value of focal length. : "))
            m=float(input("enter the value of magnification. : "))
            term_req = input("what is the term required by you(rather than the given ones): ")       
            if term_req == u:
              u = f*(1-(1/m))
              print(f"object distance (u): {u:.2f} {unit}")
            elif term_req == v:
               v = f*(1-m)
               print(f"image distance (v): {v:.2f} {unit}")
            else:
              print("invalid option choosed!")

        #given: (m) and (u)
           
        elif (responseQ == m and responseW == u) or (responseQ == u and responseW == m): 
            u=float(input("enter the value of object distance. : "))
            m=float(input("enter the value of magnification. : "))
            term_req = input("what is the term required by you(rather than the given ones): ")       
            if term_req == v:
              v = -m*u
              print(f"image distance (v): {v:.2f} {unit}")
            elif term_req == f:
               f = (m*u /(m-1))
               print(f"focal length (f): {f:.2f} {unit}")
            else:
              print("invalid option choosed!")  
        
        #given: (m) and (v)
        
        elif (responseQ == m and responseW == v) or (responseQ == v and responseW == m): 
            v=float(input("enter the value of image distance. : "))
            m=float(input("enter the value of magnification. : "))
            term_req = input("what is the term required by you(rather than the given ones): ")       
            if term_req == u:
              u = (-v/m)
              print(f"object distance (u): {u:.2f} {unit}")
            elif term_req == f:
               f = v/(1-m)
               print(f"focal length (f): {f:.2f} {unit}")
            else:
              print("invalid option choosed!")  
    
        #given: (u) and (v)

        elif (responseQ == u and responseW == v) or (responseQ == v and responseW == u): 
            v=float(input("enter the value of image distance. : "))
            u=float(input("enter the value of object distance. : "))
            term_req = input("what is the term required by you(rather than the given ones): ")       
            if term_req == m:
              m = -v/u
              print(f"magnification (m): {m:.2f}")
            elif term_req == f:
               f = ((u+v)/(u*v))**-1
               print(f"focal length (f): {f:.2f} {unit}")
            else:
              print("invalid option choosed!")      
        else:
            print("invalid option choosed!") 


    #                              ||   MIRRORS calculation done  ||


    #                              ||   LENS CALCULATION STARTED  ||      



    elif response2.lower() == "lens" :
      responseX = input("Ok,so you selected for lens,so do you like to continue with lens or rectangular slab?(reply accordinglly)")
      responseY = input("enter the unit of the value given to you except the magnification's one (like 'm' for metres or  'cm' for centimetres):   ")    
      unit="xyz"
      if responseY.lower() ==  "m":
       unit = "metre(s)"
      elif responseY.lower() == "cm":
       unit = "centimetre(s)"
      else:
       raise SystemExit("Invalid unit. Please run the program again and enter m or cm.")


      if responseX.lower() == "lens":
        print("give me the details i will find out for you (required details between:f,u,v,m only)")
        f="f"
        u="u"
        m="m"
        v="v"
        print("give me what all terms are given amongst f,v,u,m and also convert them accordingly to the Sign Convention")
        responseQ = input("enter 1st term:  ")
        responseW = input("enter 2nd term:  ")

                #given: (f) and (u)
        
        if (responseQ == f and responseW == u) or (responseQ == u and responseW == f):
            f=float(input("enter the value of focal length. : "))
            u=float(input("enter the value of object distance. : "))
            term_req = input("what is the term required by you(rather than the given ones):  ")
            if term_req == v:
              v = (1/f + 1/u)**-1
              print(f"Image distance (v): {v:.2f} {unit}")
            elif term_req == m:
                m = f/(u+f)
                print(f"Magnification (m): {m:.2f}")
            else:
                print("invalid option choosed!")      
        
        #given: (f) and (v)

        elif (responseQ == f and responseW == v) or (responseQ == v and responseW == f): 
            f=float(input("enter the value of focal length. : "))
            v=float(input("enter the value of image distance. : "))
            term_req = input("what is the term required by you(rather than the given ones): ")
            if term_req == u:
              u = (1/v - 1/f)**-1
              print(f"object distance (u): {u:.2f} {unit}")
            elif term_req == m:
               m = ((f-v)/f)
               print(f"Magnification (m): {m:.2f}")
            else:
               print("invalid option choosed!")  

        #given: (f) and (m)

        elif (responseQ == f and responseW == m) or (responseQ == m and responseW == f): 
            f=float(input("enter the value of focal length. : "))
            m=float(input("enter the value of magnification. : "))
            term_req = input("what is the term required by you(rather than the given ones): ")       
            if term_req == u:
              u = (f*(1-m))/m
              print(f"object distance (u): {u:.2f} {unit}")
            elif term_req == v:
               v = f*(1-m)
               print(f"image distance (v): {v:.2f} {unit}")
            else:
              print("invalid option choosed!")

        #given: (m) and (u)
           
        elif (responseQ == m and responseW == u) or (responseQ == u and responseW == m): 
            u=float(input("enter the value of object distance. : "))
            m=float(input("enter the value of magnification. : "))
            term_req = input("what is the term required by you(rather than the given ones): ")       
            if term_req == v:
              v = m*u
              print(f"image distance (v): {v:.2f} {unit}")
            elif term_req == f:
               f = (m*u /(1-m))
               print(f"focal length (f): {f:.2f} {unit}")
            else:
              print("invalid option choosed!")  
        
        #given: (m) and (v)
        
        elif (responseQ == m and responseW == v) or (responseQ == v and responseW == m): 
            v=float(input("enter the value of image distance. : "))
            m=float(input("enter the value of magnification. : "))
            term_req = input("what is the term required by you(rather than the given ones): ")       
            if term_req == u:
              u = (v/m)
              print(f"object distance (u): {u:.2f} {unit}")
            elif term_req == f:
               f = v/(1-m)
               print(f"focal length (f): {f:.2f} {unit}")
            else:
              print("invalid option choosed!")  
    
        #given: (u) and (v)

        elif (responseQ == u and responseW == v) or (responseQ == v and responseW == u): 
            v=float(input("enter the value of image distance. : "))
            u=float(input("enter the value of object distance. : "))
            term_req = input("what is the term required by you(rather than the given ones): ")       
            if term_req == m:
              m = v/u
              print(f"magnification (m): {m:.2f}")
            elif term_req == f:
              f = ((u-v)/(u*v))**-1
              print(f"focal length (f): {f:.2f} {unit}")
            else:
              print("invalid option choosed!")   

        else:
            print("invalid option choosed!") 

    else:
       print("write it correctly.")


