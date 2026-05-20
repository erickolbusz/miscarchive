import itertools

EXTERNAL_ONLY = True
SEPARATE_TYPE = False

def vertex(name,vx,vy,dot=True,text=None):
    dotstr2 = ""
    if dot:
        dotstr1 =  "[dot]"
        dotstr2 = " {}"
    if not dot:
        dotstr1 = ""
        if text:
            dotstr2 = " {\\(%s\\)}"%text
    return "\\vertex%s (%s) at (%.1f,%.1f)%s;"%(dotstr1,name,vx,vy,dotstr2)

def vertexinterp(name,A,B,interp,dot=True):
    dotstr = ""
    if dot:
        dotstr = " {}"
    return "\\vertex[dot] (%s) at ($(%s)!%.3f!(%s)$)%s;"%(name,A,interp,B,dotstr)

def edge(A,B,edgetype,edgelabel,reverse=False):
    return tuple((A,B,edgetype,edgelabel,reverse))

def stredge(edge):
    A,B,edgetype,edgelabel,reverse = edge

    edgestrs = []
    if edgetype != "":
        edgestrs.append(edgetype)
    if edgelabel != "":
        if reverse:
            edgestrs.append("edge label'=\\(%s\\)"%edgelabel)
        else:
            edgestrs.append("edge label=\\(%s\\)"%edgelabel)
    edgestr = (", ").join(edgestrs)

    return "(%s) -- [%s] (%s)"%(A,edgestr,B)

def getzy(zx):
    if zx == -1.7:
        return -1.91
    if zx == -1.1:
        return -1.77
    if zx == -0.8:
        return -1.75 #like 1.745
    if zx == -0.7:
        return -1.75 #like 1.741
    if zx == -0.5:
        return -1.74
    if zx == -0.4:
        return -1.72 #tiny tiny bit short
    if zx == -0.35:
        return -1.71 #tiny tiny bit over
    if zx == -0.1:
        return -1.7 #tiny bit over
    if zx == 0:
        return -1.7
    print("NO GETZ FOR", zx)
    return 3

VXA = -1.2
VYA = 0
VYAXLEAN = -0.5 #more stuff on the x leg
VYAYLEAN = 0.5 #more stuff on the x leg

VXB = -0.9
VYB = 0
VYBXLEAN = -0.5 #more stuff on the x leg
VYBYLEAN = 0.5 #more stuff on the y leg

VXC = -0.2
VYC = 0
VYCXLEAN = -0.5
VYCYLEAN = 0.5

VY = 1
DH = 0.2

XBUFFER = 0.2

# X1PHOTONV_A = vertex("PL",VXA,VYA+VY)
# Y0PHOTONV_A = vertex("PL",VXA,VYA-VY)

# HIGX1PHOTONV_B = vertex("PL",VXB,VY+DH)
# MIDX1PHOTONV_B = vertex("PL",VXB,VY)
# LOWX1PHOTONV_B = vertex("PL",VXB,VY-DH)

# LOWY0PHOTONV_B = vertex("PL",VXB,-1*VY)
# MIDY0PHOTONV_B = vertex("PL",VXB,-1*(VY-DH))
#HIGY0PHOTONV_B = vertex("PL",VXB,-1*(VY-DH)) #never used because that'd be self radiation

# HIGX1PHOTONV_C = vertex("PL",VXC,VY+DH)
# MIDX1PHOTONV_C = vertex("PL",VXC,VY)
# LOWX1PHOTONV_C = vertex("PL",VXC,VY-DH)

# LOWY0PHOTONV_C = vertex("PL",VXC,-1*VY)
# MIDY0PHOTONV_C = vertex("PL",VXC,-1*(VY-DH))
#HIGY0PHOTONV_C = vertex("PL",VXC,-1*(VY-DH))

COFFSET = 0.25

alldiagrams = []

def getpry(mode,leftphoton,countvar=0):
    if mode=="A":
        return [VYA,VYAXLEAN,VYAYLEAN][['ZL','XL','YL'].index(leftphoton)]
    if mode=="B":
        if leftphoton=='YL':
            if countvar!=0: #soft on Y
                return VYB
            return VYBYLEAN
        return VYBXLEAN
    if mode=="C":
        if leftphoton=='YL':
            if countvar==2: #no soft on Y
                return VYC
            return VYCYLEAN
        return VYCXLEAN

for softis in itertools.combinations_with_replacement([0,1,2],2):
    for leftphoton in ['XL','YL','ZL']:
        external = False
        
        if leftphoton == 'XL': #photon on X leg
            leftvs = []
            leftlines = [edge("z1","za","",""), edge("z2","zb","","")]
            
            mode = ["C","B","A"][softis.count(2)]
            if mode=="A":
                #both insertions on the horizontal
                leftvs.append(vertex("z1",-0.7,getzy(-0.7),False,"z_1"))
                leftvs.append(vertex("z2",0,getzy(0),False,"z_2"))
                
                onshelly = VYAXLEAN
                leftvs.append(vertex("za",-0.7,VYAXLEAN))
                leftvs.append(vertex("zb",0,VYAXLEAN))
                leftvs.append(vertex("VL",VXA,VYAXLEAN))
                leftvs.append(vertex("VR",-VXA,VYAXLEAN))
	    
                #be in the middle because nothing on that line
                leftvs.append(vertex("PL",VXA,VYAXLEAN+VY))

                leftonshell = "zb"
                
                leftlines.append(edge("x1","PL","","p_2",True))
                leftlines.append(edge("PL","VL","",""))
                leftlines.append(edge("y0","VL","","p_1"))

                leftlines.append(edge("VL","za","",""))
                leftlines.append(edge("za","zb","",""))

            elif mode=="B":
                #one insertion on the horizontal
                onshelly = VYBXLEAN
                leftvs.append(vertex("z2",-0.35,getzy(-0.35),False,"z_2"))
                leftvs.append(vertex("zb",-0.35,VYBXLEAN))
                leftvs.append(vertex("VL",VXB,VYBXLEAN))
                leftvs.append(vertex("VR",-VXA,VYBXLEAN))

                #from XL: not in the middle based on z1 position
                if softis.count(0)>0:
                    #above the photon -> put it lower
                    leftvs.append(vertex("PL",VXB,VYBXLEAN+VY-DH))
                    leftvs.append(vertexinterp("za","x1","PL",XBUFFER+(1-XBUFFER)/2))
                    
                    leftlines.append(edge("x1","za","","p_2",True))
                    leftlines.append(edge("za","PL","",""))
                    leftlines.append(edge("PL","VL","",""))
                else:
                    #below the photon -> put it higher
                    leftvs.append(vertex("PL",VXB,VYBXLEAN+VY+DH))
                    leftvs.append(vertexinterp("za","PL","VL",0.5))
                    
                    leftlines.append(edge("x1","PL","","p_2",True))
                    leftlines.append(edge("PL","za","",""))
                    leftlines.append(edge("za","VL","",""))
                
                leftlines.append(edge("y0","VL","","p_1",True))
                leftlines.append(edge("VL","zb","",""))

                leftonshell = "zb"
            
            else: #C
                onshelly = VYCXLEAN
                leftvs.append(vertex("VL",VXC,VYCXLEAN))
                leftvs.append(vertex("VR",-VXA,VYCXLEAN))
                #neither are on the horizontal
                aboves = softis.count(0)
                if aboves==0:
                    #x1 photon z1 z2
                    leftvs.append(vertex("PL",VXC,VYCXLEAN+VY+DH))
                    # leftvs.append(HIGX1PHOTONV_C)
                    leftvs.append(vertexinterp("za","PL","VL",1/3))
                    leftvs.append(vertexinterp("zb","PL","VL",2/3))
                    leftlines.append(edge("x1","PL","","p_2",True))
                    leftlines.append(edge("PL","za","",""))
                    leftlines.append(edge("za","zb","",""))
                    leftlines.append(edge("zb","VL","",""))             
                elif aboves==1:
                    #x1 z1 photon z2
                    leftvs.append(vertex("PL",VXC,VYCXLEAN+VY))
                    # leftvs.append(MIDX1PHOTONV_C)
                    leftvs.append(vertexinterp("za","x1","PL",XBUFFER+(1-XBUFFER)/2))
                    leftvs.append(vertexinterp("zb","PL","VL",0.5))
                    leftlines.append(edge("x1","za","","p_2",True))
                    leftlines.append(edge("za","PL","",""))
                    leftlines.append(edge("PL","zb","",""))
                    leftlines.append(edge("zb","VL","",""))
                else:
                    #x1 z1 z2 photon
                    leftvs.append(vertex("PL",VXC,VYCXLEAN+VY-DH))
                    # leftvs.append(LOWX1PHOTONV_C)
                    leftvs.append(vertexinterp("za","x1","PL",XBUFFER+(1-XBUFFER)/3))
                    leftvs.append(vertexinterp("zb","x1","PL",XBUFFER+2*(1-XBUFFER)/3))
                    leftlines.append(edge("x1","za","","p_2",True))
                    leftlines.append(edge("za","zb","",""))
                    leftlines.append(edge("zb","PL","",""))
                    leftlines.append(edge("PL","VL","",""))

                    external = True
                    
                leftlines.append(edge("y0","VL","","p_1",True))
                
                leftonshell = "VL"

        elif leftphoton == 'YL':
            leftvs = []
            leftlines = [edge("z1","za","",""), edge("z2","zb","","")]

            mode = ["C","B","A"][softis.count(2)]
            
            if mode=="A":
                #both insertions on the horizontal
                lpend = -0.7
                leftvs.append(vertex("z1",-0.7,getzy(-0.7),False,"z_1"))
                leftvs.append(vertex("z2",0,getzy(0),False,"z_2"))
                
                onshelly = VYAYLEAN
                leftvs.append(vertex("za",-0.7,VYAYLEAN))
                leftvs.append(vertex("zb",0,VYAYLEAN))
                leftvs.append(vertex("VL",VXA,VYAYLEAN))
                leftvs.append(vertex("VR",-VXA,VYAYLEAN))
        
                #be in the middle because nothing on that line
                leftvs.append(vertex("PL",VXA,VYAYLEAN-VY))

                leftonshell = "zb"
                
                leftlines.append(edge("x1","VL","","p_2",True))
                leftlines.append(edge("VL","PL","",""))
                leftlines.append(edge("y0","PL","","p_1"))

                leftlines.append(edge("VL","za","",""))
                leftlines.append(edge("za","zb","",""))

            elif mode=="B":
                #one insertion on the horizontal
                #from YL: might not be in the middle based on z1 position
                lpend = -0.35
                if softis.count(0)>0:
                    #on the x1 line -> keep
                    onshelly = VYB
                    leftvs.append(vertex("z2",-0.35,getzy(-0.35),False,"z_2"))
                    leftvs.append(vertex("zb",-0.35,VYB))
                    leftvs.append(vertex("VL",VXB,VYB))
                    leftvs.append(vertex("VR",-VXA,VYB))
                
                    leftvs.append(vertex("PL",VXB,VYB-1*(VY-DH)))
                    leftvs.append(vertexinterp("za","x1","VL",XBUFFER+(1-XBUFFER)/2))
                    leftlines.append(edge("x1","za","","p_2",True))
                    leftlines.append(edge("za","VL","",""))
                    leftlines.append(edge("y0","PL","","p_1",True))
                    leftlines.append(edge("PL","VL","",""))
                else:
                    #on the y0 leg -> put it lower
                    onshelly = VYBYLEAN
                    leftvs.append(vertex("z2",-0.35,getzy(-0.35),False,"z_2"))
                    leftvs.append(vertex("zb",-0.35,VYBYLEAN))
                    leftvs.append(vertex("VL",VXB,VYBYLEAN))
                    leftvs.append(vertex("VR",-VXA,VYBYLEAN))
                
                    leftvs.append(vertex("PL",VXB,VYBYLEAN-1*VY))
                    leftvs.append(vertexinterp("za","PL","VL",0.5))
                    
                    leftlines.append(edge("x1","VL","","p_2",True))
                    leftlines.append(edge("y0","PL","","p_1",True))
                    leftlines.append(edge("PL","za","",""))
                    leftlines.append(edge("za","VL","",""))
                
                leftlines.append(edge("VL","zb","",""))

                leftonshell = "zb"

            else: #C
                #neither are on the horizontal
                aboves = softis.count(0)
                if aboves==0:
                    #x1 V
                    #y0 photon zb za V
                    onshelly = VYCYLEAN
                    leftvs.append(vertex("VL",VXC,VYCYLEAN))
                    leftvs.append(vertex("VR",-VXA,VYCYLEAN))
                    leftvs.append(vertex("PL",VXC,VYCYLEAN-VY))
                    # leftvs.append(LOWY0PHOTONV_C)
                    leftvs.append(vertexinterp("za","PL","VL",2/3))
                    leftvs.append(vertexinterp("zb","PL","VL",1/3))
                    leftlines.append(edge("x1","VL","","p_2",True))
                    leftlines.append(edge("y0","PL","","p_1",True))
                    leftlines.append(edge("PL","zb","",""))
                    leftlines.append(edge("zb","za","",""))
                    leftlines.append(edge("za","VL","",""))
                elif aboves==1:
                    #x1 za V
                    #y0 photon zb V
                    onshelly = VYCYLEAN
                    leftvs.append(vertex("VL",VXC,VYCYLEAN))
                    leftvs.append(vertex("VR",-VXA,VYCYLEAN))
                    leftvs.append(vertex("PL",VXC,VYCYLEAN-VY))
                    # leftvs.append(LOWY0PHOTONV_C)
                    leftvs.append(vertexinterp("za","x1","VL",XBUFFER+(1-XBUFFER)/2))
                    leftvs.append(vertexinterp("zb","PL","VL",0.5))
                    leftlines.append(edge("x1","za","","p_2",True))
                    leftlines.append(edge("za","VL","",""))
                    leftlines.append(edge("y0","PL","","p_1",True))
                    leftlines.append(edge("PL","zb","",""))
                    leftlines.append(edge("zb","VL","",""))
                else: 
                    #x1 za zb V
                    #y0 photon V
                    onshelly = VYC
                    leftvs.append(vertex("VL",VXC,VYC))
                    leftvs.append(vertex("VR",-VXA,VYC))
                    leftvs.append(vertex("PL",VXC,VYC-VY))
                    # leftvs.append(MIDY0PHOTONV_C)
                    leftvs.append(vertexinterp("za","x1","VL",XBUFFER+(1-XBUFFER)/3))
                    leftvs.append(vertexinterp("zb","x1","VL",XBUFFER+2*(1-XBUFFER)/3))
                    leftlines.append(edge("x1","za","","p_2",True))
                    leftlines.append(edge("za","zb","",""))
                    leftlines.append(edge("zb","VL","",""))
                    leftlines.append(edge("y0","PL","","p_1"))
                    leftlines.append(edge("PL","VL","",""))

                    external = True
                
                leftonshell = "VL"

        else: #ZL
            leftvs = []
            leftlines = [edge("z1","za","",""), edge("z2","zb","","")]

            mode = ["A","B","C"][softis.count(0)]
            if mode=="A":
                insides = softis.count(1)

                #rightmost anchor at 0
                #leftmost at -0.7
                #-> middle at -0.35
                if insides==0:
                    #V photon za zb
                    leftvs.append(vertex("z1",-0.4,getzy(-0.4),False,"z_1"))
                    leftvs.append(vertex("z2",0,getzy(0),False,"z_2"))
                    
                    leftvs.append(vertex("PL",-0.8,VYA))
                    leftvs.append(vertex("za",-0.4,VYA))
                    leftvs.append(vertex("zb",0,VYA))
                    leftlines.append(edge("VL","PL","",""))
                    leftlines.append(edge("PL","za","",""))
                    leftlines.append(edge("za","zb","",""))
                    leftonshell = "zb"
                elif insides==1:
                    #V za photon zb
                    leftvs.append(vertex("z1",-0.8,getzy(-0.8),False,"z_1"))
                    leftvs.append(vertex("z2",0,getzy(0),False,"z_2"))
                    
                    leftvs.append(vertex("za",-0.8,VYA))
                    leftvs.append(vertex("PL",-0.4,VYA))
                    leftvs.append(vertex("zb",0,VYA))
                    leftlines.append(edge("VL","za","",""))
                    leftlines.append(edge("za","PL","",""))
                    leftlines.append(edge("PL","zb","",""))
                    leftonshell = "zb"
                else:
                    #V za zb photon
                    leftvs.append(vertex("z1",-0.8,getzy(-0.8),False,"z_1"))
                    leftvs.append(vertex("z2",-0.4,getzy(-0.4),False,"z_2"))
                    
                    leftvs.append(vertex("za",-0.8,VYA))
                    leftvs.append(vertex("zb",-0.4,VYA))
                    leftvs.append(vertex("PL",0,VYA))
                    leftlines.append(edge("VL","za","",""))
                    leftlines.append(edge("za","zb","",""))
                    leftlines.append(edge("zb","PL","",""))
                    leftonshell = "PL"

                onshelly = VYA
                leftvs.append(vertex("VL",VXA,VYA))
                leftvs.append(vertex("VR",-VXA,VYA))
                leftlines.append(edge("x1","VL","","p_2",True))
                leftlines.append(edge("y0","VL","","p_1"))

            elif mode=="B":
                #one on x1 leg one horizontal
                insides = softis.count(1)
                
                onshelly = VYBXLEAN
                leftvs.append(vertex("VL",VXB,VYBXLEAN))
                leftvs.append(vertex("VR",-VXA,VYBXLEAN))
                
                if insides>0:
                    #VL zb photon
                    leftvs.append(vertex("z2",-0.5,getzy(-0.5),False,"z_2"))
                    leftvs.append(vertex("zb",-0.5,VYBXLEAN))
                    leftvs.append(vertex("PL",-0.1,VYBXLEAN))
                    leftlines.append(edge("VL","zb","",""))
                    leftlines.append(edge("zb","PL","",""))
                    leftonshell = "PL"
                else:
                    #VL photon zb
                    leftvs.append(vertex("z2",-0.1,getzy(-0.1),False,"z_2"))
                    leftvs.append(vertex("PL",-0.5,VYBXLEAN))
                    leftvs.append(vertex("zb",-0.1,VYBXLEAN))
                    leftlines.append(edge("VL","PL","",""))
                    leftlines.append(edge("PL","zb","",""))
                    leftonshell = "zb"

                leftvs.append(vertexinterp("za","x1","VL",XBUFFER+(1-XBUFFER)/2))
                leftlines.append(edge("x1","za","","p_2",True))
                leftlines.append(edge("za","VL","",""))
                leftlines.append(edge("y0","VL","","p_1",True))

            else: #C
                #both on x1 leg
                onshelly = VYCXLEAN
                leftvs.append(vertex("VL",VXC,VYCXLEAN))
                leftvs.append(vertex("VR",-VXA,VYCXLEAN))
                leftvs.append(vertexinterp("za","x1","VL",XBUFFER+(1-XBUFFER)/3))
                leftvs.append(vertexinterp("zb","x1","VL",XBUFFER+2*(1-XBUFFER)/3))
                leftvs.append(vertex("PL",0.15,VYCXLEAN))
                leftlines.append(edge("x1","za","","p_2",True))
                leftlines.append(edge("za","zb","",""))
                leftlines.append(edge("zb","VL","",""))
                leftlines.append(edge("y0","VL","","p_1",True))
                leftlines.append(edge("VL","PL","",""))

                external = True

                leftonshell = "PL"

        for rightphoton in ['XR','YR','ZR']:
            rightvs = []
            rightlines = []
            if rightphoton == 'XR':
                prx = 1.2
                pry = 1
                rightlines.append(edge("x2","PR","","p_2"))
                rightlines.append(edge("PR","VR","",""))
                rightlines.append(edge("y2","VR","","p_1'",True))
                rightonshell = "VR"
            elif rightphoton == 'YR':
                prx = 1.2
                pry = -1
                rightlines.append(edge("x2","VR","","p_2"))
                rightlines.append(edge("y2","PR","","p_1'",True))
                rightlines.append(edge("PR","VR","",""))
                rightonshell = "VR"
            else: #zr
                prx = 0.85
                if mode=='B' or mode=='C':
                    pry = getpry(mode,leftphoton,softis.count(0))
                else:
                    pry = getpry(mode,leftphoton)
                rightlines.append(edge("x2","VR","","p_2"))
                rightlines.append(edge("y2","VR","","p_1'",True))
                rightlines.append(edge("VR","PR","",""))
                rightonshell = "PR"

            #print(prx,pry,mode,leftphoton,rightphoton,softis.count(0))
            rightvs.append(vertex("PR",prx,pry))

            onshellline = edge(leftonshell,rightonshell,"","")

            alldiagrams.append({"mode":mode,
                                "leftlines":leftlines,
                                "leftvs":leftvs,
                                "rightlines":rightlines,
                                "rightvs":rightvs,
                                "onshell":onshellline,
                                "ML":leftphoton,
                                "MR":rightphoton,
                                "leftonshell":leftonshell,
                                "onshelly":onshelly,
                                "external":external})


#ASSUME THAT
#skeleton + x, y, z, parton choices -> uniquely determine graph
#code will complain if not

def makeqline(ed):
    return edge(ed[0],ed[1],"fermion",ed[2],ed[3])

def makegline(ed):
    return edge(ed[0],ed[1],"gluon",ed[2],ed[3])

def hasv(ed,v):
    if v==ed[0]:
        return (True,ed[1])
    elif v==ed[1]:
        return (True,ed[0])
    return (False,"")

DEADENDSTR="BAD"
def getthirdline(lines):
    tmp = [_ for _ in lines]
    tmp.sort(key=lambda x: -len(x))
    line1 = tmp[0]
    line2 = tmp[1]
    if line1=='q':
        if line2=='q':
            return 'g'
        elif line2=='g':
            return 'q'
        elif line2=='photon':
            return 'q'
    elif line1=='g':
        if line2=='q':
            return 'q'
        elif line2=='g':
            return 'g'
    elif line1=='photon':
        if line2=='q':
            return 'q'
    return DEADENDSTR


todrawdiagrams = {}

for xp in ['g','q']:
    for yp in ['g','q']:
        for zp in ['g','q']:
            diagtype = xp+yp+zp
            todrawtype = []
            
            for skeleton in alldiagrams:
                
                #make dict of vertex: [[what they connect to], [what lines they are], count set]
                #vl vr pr pl za zb are all vertices
                verticestree = {}
                for v in ['VL','VR','za','zb']:
                    verticestree[v] = [[],[],0]
                for v in ['PL','PR']:
                    verticestree[v] = [['Q'+v[1]],['photon'],1]

                #populate vertex structure
                #x1 x2 y0 y2 z1 z2 only bind once and we know the leg already
                for ed in skeleton['leftlines']+skeleton['rightlines']+[skeleton['onshell']]:
                    if ed[0] in verticestree:
                        this = ed[0]
                        other = ed[1]
                        verticestree[this][0].append(other)
                        if other in ['x1','x2']:
                            verticestree[this][1].append(xp)
                            verticestree[this][2]+=1
                        elif other in ['y0','y2']:
                            verticestree[this][1].append(yp)
                            verticestree[this][2]+=1
                        elif other in ['z1','z2']:
                            verticestree[this][1].append(zp)
                            verticestree[this][2]+=1
                        else:
                            verticestree[this][1].append(ed[2])
                    if ed[1] in verticestree:
                        this = ed[1]
                        other = ed[0]
                        verticestree[this][0].append(other)
                        if other in ['x1','x2']:
                            verticestree[this][1].append(xp)
                            verticestree[this][2]+=1
                        elif other in ['y0','y2']:
                            verticestree[this][1].append(yp)
                            verticestree[this][2]+=1
                        elif other in ['z1','z2']:
                            verticestree[this][1].append(zp)
                            verticestree[this][2]+=1
                        else:
                            verticestree[this][1].append(ed[2])
                    
                def gettwos():
                    return [v for v in verticestree if verticestree[v][2] == 2]
                def getfull():
                    return [v for v in verticestree if verticestree[v][2] == 3]

                isvalid = True
                
                #print("START")
                while len(gettwos())>0:
                    #for v in verticestree:
                        #print(v, verticestree[v])
                    currvert = gettwos()[0] #pick the first one we have to do
                    currlines = verticestree[currvert][1] #get its lines
                    third = getthirdline(currlines) #third line is determined
                    if third == DEADENDSTR: #might be gg
                        isvalid = False
                        #print("GOODBYE")
                        break
                    replaceindex = currlines.index("") #where are we putting this in
                    replacevertex = verticestree[currvert][0][replaceindex] #which vertex is it for
                    verticestree[currvert][1][currlines.index("")] = third #put it in
                    verticestree[currvert][2] += 1

                    #if A is connected to B then B is also connected to A
                    if replacevertex in verticestree:
                        #find A in B's list
                        #print(currvert, currlines, third, replaceindex, replacevertex, verticestree[replacevertex][0])
                        replaceindex = verticestree[replacevertex][0].index(currvert)
                        verticestree[replacevertex][1][replaceindex] = third
                        verticestree[replacevertex][2] += 1
                    #print()

    
                #one last check -- we might've filled something in and walked away not knowing it was bad
                for v in verticestree:
                    eds = verticestree[v][1]
                    if getthirdline([eds[0],eds[1],""]) != eds[2]:
                        isvalid = False
                        break

                if not isvalid:
                    #print("NOT VALID!!!!!!!!!")
                    #print()
                    continue

                if len(getfull()) != 6:
                    print("MAJOR ERROR -- COULD NOT UNIQUELY DETERMINE DIAGRAM")
                    for v in verticestree:
                        print(v, verticestree[v])
                    print(skeleton)
                    raise ValueError
      
##                print("END")
##                for v in verticestree:
##                    print(v, verticestree[v])

                edgelist = []
                fermionedges = []
                for l in skeleton['leftlines']+skeleton['rightlines']+[skeleton['onshell']]:
                    A,B,edgetype,edgelabel,reverse = l
                    try:
                        Bi = verticestree[A][0].index(B)
                        edgetype = verticestree[A][1][Bi]
                    except KeyError:
                        Ai = verticestree[B][0].index(A)
                        edgetype = verticestree[B][1][Ai]
                    typestr = ""
                    if edgetype == "q":
                        fermionedges.append(edge(A,B,"",edgelabel,reverse))
                    elif edgetype == "g":
                        edgelist.append(edge(A,B,"gluon",edgelabel,reverse))
                    elif edgetype == "photon":
                        edgelist.append(edge(A,B,"photon",edgelabel,reverse))
                    
                #now follow fermion loops and find the directions of the external lines
                fermionchains = []
                while len(fermionedges)>0:
                    curredge = fermionedges.pop(0)
                    currchain = [curredge]

                    endv = curredge[0]
                    currv = curredge[1]

##                    print("END IS", endv)
                    while currv != endv:
##                        print("LOOKING FOR", currv)
                        #find the next edge
                        vnext = (False,"")
                        for ed in fermionedges:
                            vnext = hasv(ed,currv)
                            if vnext[0]:
##                                print("FOUND", ed)
                                #this is next
                                fermionedges.remove(ed)

                                #possibly reverse this edge
                                if currv == ed[1]:
##                                    print("REVERSING ->", edge(ed[1],ed[0],ed[2],ed[3],not ed[4]))
                                    currchain.append(edge(ed[1],ed[0],ed[2],ed[3],not ed[4]))
                                else:
##                                    print("APPENDING", ed)
                                    currchain.append(ed)
                            
                                currv = vnext[1]
                                break
                                
                        if not vnext[0]: #couldn't find next
                            print("COULD NOT COMPLETE FERMION LOOP??")
                            print(currchain)
                            print(edgelist)
                            raise ValueError

                        #tie x1 to x2, etc
                        xvs = ['x1','x2']
                        yvs = ['y0','y2']
                        zvs = ['z1','z2']
                        if currv in xvs:
                            currv = xvs[1-xvs.index(currv)]
                        if currv in yvs:
                            currv = yvs[1-yvs.index(currv)]
                        if currv in zvs:
                            currv = zvs[1-zvs.index(currv)]

                    fermionchains.append(currchain)                    

                #now follow each chain and draw fermion/antifermion arrows on the external legs only
##                for _ in fermionchains:
##                    print(_)
##                print()
                for chain in fermionchains:

                    #determine direction using one external leg
                    dirfound = False

                    #x and y should determine the directions
                    for ed in chain:
                        for posdirext in ['x1','y0']: #these should be the 0 for fermion
                            if posdirext in ed:
                                dirfound = True
                                if posdirext == ed[0]:
                                    anti = False
                                    break
                                else:
                                    anti = True
                                    break
                        if dirfound:
                            break
                    #if not then z does
                    if not dirfound:
                        for ed in chain:
                            if 'z1' in ed:
                                dirfound = True
                                if posdirext == ed[0]:
                                    anti = False
                                    break
                                else:
                                    anti = True
                                    break
                            if dirfound:
                                break

                    if anti:
                        label = "anti fermion"
                    else:
                        label = "fermion"
                        
                    for ed in chain:
                        external = False
                        for ext in ['x1','x2','y0','y2','z1','z2']:
                            if ext in ed:
                                external = True
                                break
                        if external:
                            edgelist.append(edge(ed[0],ed[1],label,ed[3],ed[4]))
                        else:
                            edgelist.append(ed)                   
                
                todrawtype.append({"mode":skeleton['mode'],
                                       "lines":edgelist,
                                       "leftvs":skeleton['leftvs'],
                                       "rightvs":skeleton['rightvs'],
                                       "ML":skeleton['ML'],
                                       "MR":skeleton['MR'],
                                       "leftonshell":skeleton['leftonshell'],
                                       "onshelly":skeleton['onshelly'],
                                       "external":skeleton['external']})
##                raise ValueError
            todrawdiagrams[diagtype] = todrawtype


vla = '''\\newcommand{\\verticesleftA}{
    \\rightcutdiagram
    % from p
    \\vertex (x2) at ( 1.5,2) {\\(x_2\\)};
    \\vertex (x1) at (-1.5,2) {\\(x_1\\)};
    % from A
    \\vertex (y0) at (-1.5,-1.85) {\\(0\\)};
    \\vertex (y2) at ( 1.5,-1.85) {\\(y_2\\)};
}'''

vlb = '''\\newcommand{\\verticesleftB}{
    \\rightcutdiagram
    % from p    
    \\vertex (x2) at ( 1.5,2) {\\(x_2\\)};
    \\vertex (x1) at (-1.5,2) {\\(x_1\\)};
    % from A
    \\vertex (y0) at (-1.2,-1.8) {\\(0\\)};
    \\vertex (y2) at ( 1.5,-1.85) {\\(y_2\\)};
    % soft outside -- can't be vertical
    \\vertex (z1) at (-1.7,'''+"%.2f"%getzy(-1.7)+''') {\\(z_1\\)};
}'''

vlc = '''\\newcommand{\\verticesleftC}{
    \\rightcutdiagram
    % from p
    \\vertex (x2) at ( 1.5,2) {\\(x_2\\)};
    \\vertex (x1) at (-1.5,2) {\\(x_1\\)};
    % from A
    \\vertex (y0) at (-0.5,-1.71) {\\(0\\)};
    \\vertex (y2) at ( 1.5,-1.85) {\\(y_2\\)};
    % soft outside -- can't be vertical
    \\vertex (z1) at (-1.7,'''+"%.2f"%getzy(-1.7)+''') {\\(z_1\\)};
    \\vertex (z2) at (-1.1,'''+"%.2f"%getzy(-1.1)+''') {\\(z_2\\)};
}'''

if SEPARATE_TYPE:
    for diagtype in todrawdiagrams:
        with open("rightcutdiagrams-%s.tex"%diagtype,"w") as f:
            f.write('''%!TeX program = lualatex
    \\documentclass[preview]{standalone}%\\documentclass[]{article}%
    \\usepackage[margin=0.8cm]{geometry}
    \\usepackage{tikz-feynman}
    \\usepackage{amsmath}
    \\usepackage{amsfonts}
    \\usepackage{amssymb}
    \\usepackage{enumitem}
    \\usepackage{xcolor}
    \\usepackage{slashed}
    \\usepackage{xsavebox}
    \\usepackage{sectsty}
    \\usepackage{subcaption}
    \\paragraphfont{\\color{red!80!white}}
    \\captionsetup[subfigure]{labelfont=Huge}

    % tikz save figs
    %\\usetikzlibrary{external}
    %\\tikzexternalize[prefix=figs/]
    % \\tikzset{external/force remake}

    \\tikzset{middlearrow/.style={
            decoration={markings,
                mark= at position 0.7 with {\\arrow{#1}},
            },
            postaction={decorate}
        }
    }

    \\usepackage{tikz}
    \\usetikzlibrary{patterns,arrows.meta}
    \\usetikzlibrary{decorations.pathmorphing,decorations.markings,trees,calc,shapes.geometric}


    \\newcommand{\\rightcutdiagram}{
        % Proton lines
        \\draw[double, thick, middlearrow={stealth}] (-2.5,-2) -- (-2,-2);
        \\draw[double, thick, middlearrow={stealth}] (2,-2) -- (2.5,-2);
        \\draw[double, thick, middlearrow={stealth}] (-2.5,2) -- (-2,2);
        \\draw[double, thick, middlearrow={stealth}] (2,2) -- (2.5,2);
        \\node at (-2.25,2.3) {\\(P_B^-\\)};
        \\node at (2.25,2.3) {\\(P_B^-\\)};
        \\node at (-2.25,-2.3) {\\(P_A^+\\)};
        \\node at (2.25,-2.3) {\\(P_A^+\\)};
        % PDFs
        \\draw[fill=lightgray] (0,-2) ellipse (2 and 0.5);
        \\draw[fill=lightgray] (0, 2) ellipse (2 and 0.3);
        % cut line
        \\draw[dashed] (0.5,-2.7) -- (0.5,2.7);
    }

    ''')
            f.write(vla)
            f.write(vlb)
            f.write(vlc)
            f.write('''

    \\tikzfeynmanset{compat=1.1.0}
    \\title{}
    \\author{}
    \\date{\\today}

    \\begin{document}
    ''')

            DIAGNUM=0
            diags = todrawdiagrams[diagtype]
            #outstr = "\\section*{%s -- %d}\n"%(diagtype, len(diags))
            outstr = ""
            gooddiags = []
            
            for diag in diags:
                if EXTERNAL_ONLY:
                    if diag['external']:
                        gooddiags.append(DIAGNUM)
                else:
                    gooddiags.append(DIAGNUM)
                outstr += "\\begin{xlrbox}{diag%d}"%DIAGNUM
                print("??????")
                outstr += "\\begin{tikzpicture}[baseline=(current bounding box.center), scale=1.2]\n"
                outstr += "\\begin{feynman}[small]\n"
                outstr += "\\verticesleft%s\n"%diag["mode"]
                
                for v in diag["leftvs"]:
                    outstr += v+"\n"
                for v in diag["rightvs"]:
                    outstr += v+"\n"
                    
                #and to draw the photon lines
                pmy = diag['onshelly']+0.5
                if diag["ML"]=="ZL" or diag["MR"]=="ZR":
                    outstr += vertex("PM",0.5,pmy,False)#+"\n"

                if diag["ML"]=="ZL":
                    outstr += vertexinterp("QL","PL","PM",0.5,False)+"\n"
                else:
                    if diag["mode"]!="C" and diag['leftonshell']!="PL":
                        outstr += vertexinterp("QL","PL","PR",0.15,False)+"\n"
                    else:
                        outstr += vertexinterp("QL","PL","PR",0.2,False)+"\n"

                if diag["MR"]=="ZR":
                    outstr += vertexinterp("QR","PM","PR",0.5,False)+"\n"
                else:
                    outstr += vertexinterp("QR","PL","PR",0.8,False)+"\n"

                outstr += "\\diagram* {\n"
                for l in diag["lines"]:
                    outstr += stredge(l)+",\n"

                #photon lines
                outstr += "(PL) -- [photon] (QL);\n"
                outstr += "(PR) -- [photon] (QR);\n"
                
                outstr += "};\n"
                outstr += "\\end{feynman}\n"
                outstr += "\\end{tikzpicture}\n"
                outstr += "\\end{xlrbox}\n\n"
                DIAGNUM+=1

            f.write(outstr)


            DIAGPERFIG = 24
            DIAGPERROW = 4 #obv has to go into the above

            FIGNUM=0

            print(diagtype, len(gooddiags))
            f.write("\n\n\n")
            while FIGNUM<len(gooddiags):
                figi=FIGNUM % DIAGPERFIG
                
                if FIGNUM % DIAGPERFIG == 0:
                    if FIGNUM != 0:
                        f.write("\\label{fig:rightcutdiagrams%d}\n"%(FIGNUM//DIAGPERFIG))
                        f.write("\\end{figure}\n")
                        f.write("\n\\vspace{1.5mm}\n\n")
                        f.write("\\end{minipage}\n")
                    f.write("\\begin{minipage}{\\textwidth}\n")
                    f.write("\n\\vspace{1.5mm}\n\n")
                    f.write("\\begin{figure}\n")

                rowi=FIGNUM % DIAGPERROW

                f.write("\\begin{subfigure}{0.23\\textwidth}\n")
                f.write("\\centering\n")
                f.write("\\resizebox{\\linewidth}{!}{\\xusebox{diag%d}}\n"%gooddiags[FIGNUM])
                #f.write("\\xusebox{diag%d}\n"%FIGNUM)
                f.write("\\caption{}\n")
                f.write("\\end{subfigure}\n")

                if rowi==(DIAGPERROW-1):
                    f.write("\n\\vspace{1.5mm}\n\n")
                else:
                    f.write("\\hfill\n")

                FIGNUM+=1
                
            f.write("\\label{fig:rightcutdiagrams%d}\n"%(FIGNUM//DIAGPERFIG))
            f.write("\\end{figure}\n")
            f.write("\n\\vspace{1.5mm}\n\n")
            f.write("\\end{minipage}\n")

            f.write("\\end{document}")
else:
    with open("rightcutdiagrams-ALLEXTERNAL.tex","w") as f:
        f.write('''%!TeX program = lualatex
\\documentclass[preview]{standalone}%\\documentclass[]{article}%
\\usepackage[margin=0.8cm]{geometry}
\\usepackage{tikz-feynman}
\\usepackage{amsmath}
\\usepackage{amsfonts}
\\usepackage{amssymb}
\\usepackage{enumitem}
\\usepackage{xcolor}
\\usepackage{slashed}
\\usepackage{xsavebox}
\\usepackage{sectsty}
\\usepackage{subcaption}
\\paragraphfont{\\color{red!80!white}}
\\captionsetup[subfigure]{labelfont=large}

% tikz save figs
%\\usetikzlibrary{external}
%\\tikzexternalize[prefix=figs/]
% \\tikzset{external/force remake}

\\tikzset{middlearrow/.style={
        decoration={markings,
            mark= at position 0.7 with {\\arrow{#1}},
        },
        postaction={decorate}
    }
}

\\usepackage{tikz}
\\usetikzlibrary{patterns,arrows.meta}
\\usetikzlibrary{decorations.pathmorphing,decorations.markings,trees,calc,shapes.geometric}


\\newcommand{\\rightcutdiagram}{
    % Proton lines
    \\draw[double, thick, middlearrow={stealth}] (-2.5,-2) -- (-2,-2);
    \\draw[double, thick, middlearrow={stealth}] (2,-2) -- (2.5,-2);
    \\draw[double, thick, middlearrow={stealth}] (-2.5,2) -- (-2,2);
    \\draw[double, thick, middlearrow={stealth}] (2,2) -- (2.5,2);
    \\node at (-2.25,2.3) {\\(P_B^-\\)};
    \\node at (2.25,2.3) {\\(P_B^-\\)};
    \\node at (-2.25,-2.3) {\\(P_A^+\\)};
    \\node at (2.25,-2.3) {\\(P_A^+\\)};
    % PDFs
    \\draw[fill=lightgray] (0,-2) ellipse (2 and 0.5);
    \\draw[fill=lightgray] (0, 2) ellipse (2 and 0.3);
    % cut line
    \\draw[dashed] (0.5,-2.7) -- (0.5,2.7);
}

''')
        f.write(vla)
        f.write(vlb)
        f.write(vlc)
        f.write('''

\\tikzfeynmanset{compat=1.1.0}
\\title{}
\\author{}
\\date{\\today}

\\begin{document}
''')

        DIAGNUM=0
        
        outstr = ""
        gooddiags = []
        
        for diagtype in todrawdiagrams:
            diags = todrawdiagrams[diagtype]
            #outstr = "\\section*{%s -- %d}\n"%(diagtype, len(diags))
            
            for diag in diags:
                if not EXTERNAL_ONLY or (EXTERNAL_ONLY and diag['external']):
                    gooddiags.append(DIAGNUM)
                    outstr += "\\begin{xlrbox}{diag%d}"%DIAGNUM
                    outstr += "\\begin{tikzpicture}[baseline=(current bounding box.center), scale=1.2]\n"
                    outstr += "\\begin{feynman}[small]\n"
                    outstr += "\\verticesleft%s\n"%diag["mode"]
                    
                    for v in diag["leftvs"]:
                        outstr += v+"\n"
                    for v in diag["rightvs"]:
                        outstr += v+"\n"
                        
                    #and to draw the photon lines
                    pmy = diag['onshelly']+0.5
                    if diag["ML"]=="ZL" or diag["MR"]=="ZR":
                        outstr += vertex("PM",0.5,pmy,False)#+"\n"

                    if diag["ML"]=="ZL":
                        outstr += vertexinterp("QL","PL","PM",0.5,False)+"\n"
                    else:
                        if diag["mode"]!="C" and diag['leftonshell']!="PL":
                            outstr += vertexinterp("QL","PL","PR",0.15,False)+"\n"
                        else:
                            outstr += vertexinterp("QL","PL","PR",0.2,False)+"\n"

                    if diag["MR"]=="ZR":
                        outstr += vertexinterp("QR","PM","PR",0.5,False)+"\n"
                    else:
                        outstr += vertexinterp("QR","PL","PR",0.8,False)+"\n"

                    outstr += "\\diagram* {\n"
                    for l in diag["lines"]:
                        outstr += stredge(l)+",\n"

                    #photon lines
                    outstr += "(PL) -- [photon] (QL);\n"
                    outstr += "(PR) -- [photon] (QR);\n"
                    
                    outstr += "};\n"
                    outstr += "\\end{feynman}\n"
                    outstr += "\\end{tikzpicture}\n"
                    outstr += "\\end{xlrbox}\n\n"
                DIAGNUM+=1

        f.write(outstr)


        DIAGPERFIG = 24
        DIAGPERROW = 6 #obv has to go into the above

        FIGNUM=0

        print(gooddiags)
        print("TOTAL", len(gooddiags))
        f.write("\n\n\n")
        while FIGNUM<len(gooddiags):
            figi=FIGNUM % DIAGPERFIG
            
            if FIGNUM % DIAGPERFIG == 0:
                if FIGNUM != 0:
                    f.write("\\label{fig:rightcutdiagrams%d}\n"%(FIGNUM//DIAGPERFIG))
                    f.write("\\end{figure}\n")
                    f.write("\n\\vspace{1.5mm}\n\n")
                    f.write("\\end{minipage}\n")
                f.write("\\begin{minipage}{\\textwidth}\n")
                f.write("\n\\vspace{1.5mm}\n\n")
                f.write("\\begin{figure}\n")

            rowi=FIGNUM % DIAGPERROW

            f.write("\\begin{subfigure}{0.15\\textwidth}\n")
            f.write("\\centering\n")
            f.write("\\resizebox{\\linewidth}{!}{\\xusebox{diag%d}}\n"%gooddiags[FIGNUM])
            #f.write("\\xusebox{diag%d}\n"%FIGNUM)
            f.write("\\caption{}\n")
            f.write("\\end{subfigure}\n")

            if rowi==(DIAGPERROW-1):
                f.write("\n\\vspace{1.5mm}\n\n")
            else:
                f.write("\\hfill\n")

            FIGNUM+=1
            
        f.write("\\label{fig:rightcutdiagrams%d}\n"%(FIGNUM//DIAGPERFIG))
        f.write("\\end{figure}\n")
        f.write("\n\\vspace{1.5mm}\n\n")
        f.write("\\end{minipage}\n")

        f.write("\\end{document}")
