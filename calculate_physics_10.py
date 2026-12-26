print("Hi! myself physics calculator (developed for class 10th numericals)")
print("")
def get_val(prompt):
  while True:
    val = input(prompt).strip()
    if val == "":
      return None
    try:
      return float(val)
    except ValueError:
      print("Enter a number or press Enter to skip.")
response1 = input("so what kind of numericals do you want to solve light related or electricity? (reply in 'light' or 'electricity'):   ")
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
           print("invalid response")      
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
               f = v/(m-1)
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
              print(f"magnification distance (m): {m:.2f}")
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
      else :
       print("invalid response")  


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
              print(f"object distance (m): {m:.2f}")
            elif term_req == f:
              f = ((u-v)/(u*v))**-1
              print(f"focal length (f): {f:.2f} {unit}")
            else:
              print("invalid option choosed!")   

        else:
            print("invalid option choosed!") 

    else:
       print("write it correctly.")



elif response1.upper()== "ELECTRICITY":
    print("so you selected electricity")

    V = get_val("Voltage (V): ")
    I = get_val("Current (I): ")
    R = get_val("Resistance (R): ")
    t = get_val("Time (t): ")
    Q = get_val("Charge (Q): ")
    P = get_val("Power (P): ")
    H = get_val("Heat (H): ")
    W = get_val("work (W): ")
    l = get_val("lenght of conductor (l): ") 
    a = get_val("area of C.s (a): ")
    rho = get_val("resistivity (rho): ")
    def functions(V=None,I=None,R=None,Q=None,t=None,P=None,H=None,W=None,l=None,a=None,rho=None):
        for i in range(2):
            # I=Q/t
            if I is None and Q is not None and t is not None:
                I = Q/t 
            elif Q is None and I is not None and t is not None:   
                Q = I*t 
            elif t is None and Q is not None and I is not None: 
                t = Q/I
            
            # V = W/Q
            if V is None and Q is not None and W is not None:
                V=W/Q
            elif Q is None and W is not None and V is not None:  
                Q = W/V
            elif W is None and Q is not None and V is not None:
                W = Q*V

            # V=IR
            if V is None and I is not None and R is not None:
                V = I*R
            elif I is None and R is not None and V is not None:   
                I = V/R 
            elif R is None and I is not None and V is not None: 
                R = V/I

            # R = ρl/a
            if R is None and rho is not None and l is not None and a is not None:
                R = rho * l/a
            elif a is None and rho is not None and l is not None and R is not None:
                a = rho * l/R
            elif rho is None and R is not None and l is not None and a is not None:
                rho = R * a/l
            elif l is None and rho is not None and R is not None and a is not None:   
                l = R * a/rho

            #power
            if P is None and I is not None and V is not None:
                P = V * I
            if H is None and P is not None and t is not None:
                H = P * t    


        return {"Voltage": V, "Current": I, "Resistance": R, "Charge": Q, "Power": P, "Heat": H, "Time":t, "Work done":W,"length of wire":l,"area of crossection":a,"Resistivity":rho}   
    result = functions(V=V, I=I, R=R, Q=Q, t=t, P=P, H=H, W=W, l=l, a=a, rho=rho)
    print(result)    
