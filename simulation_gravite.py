#Ici, on importe les modules nécéssaires
import tkinter as tk
from tkinter import colorchooser
from tkinter import messagebox
import os, sys
from time import time
import math
from threading import Thread
import random
class gravite(tk.Frame):
    def __init__(self,master):
        super().__init__(master)
        #Ici, on définit les variables dont on n'aura besoin dans la suite de notre dévéloppement
        self.vitesse_initiale = 0 # Vitesse vo initiale de la boule
        self.vitesse = 0#Ici, on fait de tels sorte qu'on pourra définir la vitesse de rebond plus tard
        self.vitesse_utile = 1 ;self.duree =0# Je l'ai mis parce que sans ça , l'ordi va se planter
        self.angle = 90 #Ici, on va définir l'angle sur l'angle de la chute
        self.gravite = 1200
        self.diametre = 50
        self.rebond = 13
        self.couleur = 'blue'
        self.couleur_2 = 'white'
        #Ici, on définit la variable pret pour savoir quand exécuter la fonction ayant rapport à la gestion de la gravité
        self.pret = True ; self.ok = False # C'est self.ok qui va nous permettre de déplacer la boule sur l'écran
        #Ici, on définit d'autres choses vraiment importante pour notre survie
        self.lim_x_1 = (7/self.diametre)*(self.diametre)
        self.lim_y_1 = (7/(self.diametre))*(self.diametre)
        self.lim_x_2 = 701 - (self.diametre) -((7/(self.diametre))*(self.diametre))
        self.lim_y_2 = 570 - (self.diametre) -((7/(self.diametre))*(self.diametre))
        #Implémentation des fonctions pour le package sur l'écran
        self.cadre()
        self.menu()
        #Ici, on initie un thread qui va nous permettre de faire le lancement de la boucle pour connaitre les dimensions de la frame
        Thread(target = self.after,args = (10,self.actualite),daemon=True).start()
        #Ici, on initie un autre thread, lui sera responsable de l'affichage de la boule sur l'écran
        Thread(target = self.after,args = (10,self.placement_boule),daemon = True).start()
        #Ici, on initie le thread responsable de la trajectoire de notre boule
        Thread(target = self.after, args = (10,self.trajectoire),daemon = True).start()
        #Ici, on va configurer notre bouton commencer
        self.bouton_commencer.configure(command = lambda: Thread(target = self.lancer,daemon = True).start())
        #Ici,on initie un thread pour pouvoir déplacer le widget sur l'écran
        Thread(target = self.canva.bind,args = ('<Button-1>',self.toucher_premier),daemon = True).start()

        Thread(target = self.canva.bind,args = ('<Motion>',self.toucher),daemon = True).start()
        
        Thread(target = self.canva.bind,args = ('<ButtonRelease-1>',self.toucher_laisser),daemon = True).start()
        
        Thread(target = self.canva.bind,args = ('<Button-3>',self.choisir_couleur),daemon = True).start()
        Thread(target = self.master.bind,args = ('<Control-b>',self.choisir_couleur_1),daemon = True).start()
        Thread(target = self.master.bind,args = ('<Control-v>',self.choisir_couleur_2),daemon = True).start()

        #Ici, le bind est sur la fênetre
        Thread(target = self.master.bind,args = (('<Return>'),self.lancer_bind),daemon = True).start()
        Thread(target = self.master.bind,args = (('<BackSpace>'),self.reintialiser_bind),daemon = True).start()
        Thread(target = self.master.bind,args = (('<space>'),self.hasard_bind),daemon = True).start()
        #Ici, le bind pour la présentation
        Thread(target = self.label.bind,args = (('<Button-1>'),self.presentation),daemon = True).start()
    def presentation(self,event):
        """Cette fonction va nous permettre de nous présenter"""
        message = messagebox.showinfo("Simulation gravitationnel 2D ","Ce petit bout d'app a été réaliser par N.Canisius. \n - La touche entrée pour commencer \n - La touche Espace pour faire le random \n -La touche supprimer pour réintialiser \n - Clique droit sur l'environnement pour changer chaque couleur ou faire ctrl v ou ctrl c")
    def cadre(self):
        """Cette fonction va nous permettre de faire le cadre de la boule"""
        self.label = tk.Label(self,text = 'Environnement gravitationnel 2D',font = 'Helvetica 14',fg= 'blue',cursor = 'hand2')
        self.frame = tk.Frame(self,bg = self.couleur_2,relief = 'ridge',highlightthickness=2,highlightbackground='grey',cursor = 'target')
        self.canva = tk.Canvas(self.frame,bg='ivory')
        self.label.place(relx=0,rely = 0,relheight=0.05,relwidth = 0.7)
        self.frame.place(relx=0,rely = 0.05,relheight=0.95,relwidth = 0.7)
        self.canva.place(relheight=1,relwidth = 1)
        
    def menu(self):
        """Cette fonction va nous permettre de faire la créaction du menu de notre fenêtre"""
        #Ici, on va définir le conteneur pour garder la 
        self.boite = tk.Frame(self,bg = 'lightgrey')
        self.boite.place(relx = 0.75,rely = 0,relheight=1,relwidth=0.3)
        #Configuration des variables pour chaque élément
        self.var_gravite = tk.IntVar();self.var_gravite.set(12)
        self.var_vitesse = tk.IntVar();self.var_vitesse.set(100)
        self.var_angle = tk.IntVar();self.var_angle.set(90)
        self.var_diametre = tk.IntVar();self.var_diametre.set(50)
        self.var_rebond = tk.IntVar();self.var_rebond.set(13)
        self.temps = 0
        #Configuration des labels
        self.label_gravite = tk.Label(self.boite,text="Gravite",fg = 'green',font = 'Helvetica 14',anchor = 'w')
        self.label_vitesse = tk.Label(self.boite,text="Vitesse",fg = 'red',font = 'Helvetica 14')
        self.label_angle = tk.Label(self.boite,text="Angle",fg = 'blue',font = 'Helvetica 14',anchor='center')
        #Configuration du bouton random 
        self.random = tk.Button(self.boite,text = 'Random',font = 'Helvetica 14',fg = 'blue',activeforeground='red',cursor='hand2',command = self.hasard,takefocus=0)
        #Configuration du bouton réintialiser
        self.bouton = tk.Button(self.boite,text = 'Réintialiser',font = 'Helvetica 14',fg = 'black',activeforeground='red',cursor='hand2',command = self.reintialiser,takefocus = 0)
        #Configurer le bouton pour commencer
        self.bouton_commencer = tk.Button(self.boite,text = 'Commencer',font = 'Helvetica 14',fg = 'black',activeforeground='green',cursor='hand2',relief = 'ridge',takefocus = 0)
        #Ici, on va configurer la couleur de la boite sur la couleur du bouton
        self.boite.configure(bg=self.bouton.cget('bg'))

        #Configuration des scales
        self.scale_gravite = tk.Scale(self.boite,from_=0,to=100,orient='vertical',variable = self.var_gravite,fg='green',cursor="hand2")
        self.scale_vitesse = tk.Scale(self.boite,from_=0,to = 1000,orient='vertical',variable=self.var_vitesse,fg = 'red',cursor="hand2")
        self.scale_angle = tk.Scale(self.boite,from_ = 0,to = 180,orient = 'vertical',variable=self.var_angle,fg = 'blue',cursor="hand2")
        
        self.scale_diametre = tk.Scale(self.boite,from_ = 1,to = 400,orient = 'horizontal',variable=self.var_diametre,fg = 'purple',cursor="hand2",label = 'Diametre',font = 'Helvetica 10')
        self.scale_rebond = tk.Scale(self.boite,from_ = 1,to = 19,orient = 'horizontal',variable=self.var_rebond,fg = 'black',cursor="hand2",label = 'Rebond ',font = 'Helvetica 10')

        #Ici, on va packer les éléments
        self.bouton.place(relx = 0,rely = 0,relheight=0.1,relwidth=0.8)
        self.label_gravite.place(relx = 0,rely = 0.1,relheight = 0.1,relwidth=(1/3))
        self.label_vitesse.place(relx = 0.28,rely = 0.1,relheight = 0.1,relwidth=(1/3))
        self.label_angle.place(relx = 0.58,rely = 0.1,relheight = 0.1,relwidth=(1/3))

        self.scale_gravite.place(relx = 0,rely = 0.2,relheight = 0.5,relwidth=(1/3))
        self.scale_vitesse.place(relx = (1/3),rely = 0.2,relheight = 0.5,relwidth=(1/3))
        self.scale_angle.place(relx = (2/3),rely = 0.2,relheight = 0.5,relwidth=(1/3))
        self.scale_diametre.place(relx = 0,rely = 0.8,relheight = 0.1,relwidth=0.8)
        self.scale_rebond.place(relx = 0,rely = 0.7,relheight = 0.1,relwidth=0.8)
        #Ici, on place le bouton commencer pour pouvoir faire la simulation
        self.bouton_commencer.place(relx = 0,rely = 0.9,relheight=0.1,relwidth=0.4) 
        self.random.place(relx = 0.4,rely = 0.9,relheight=0.1,relwidth=0.4)        
        #Ici, on va définir la position de la boule avant de commencer
        self.initiale_x = (self.diametre/2) + 300
        self.initiale_y = (self.diametre/2) + 150
        self.boule_x = 0
        self.boule_y = 0

    def actualite(self):
        """Cette fonction va nous permettre de connaitre la largeur et la hauteur de la frame contenant le canva,self.frame """
        self.diametre = self.var_diametre.get()
        self.longueur = self.frame.winfo_height()
        self.largeur = self.frame.winfo_width()
        self.rebond = self.var_rebond.get()
        self.gravite = 60 * self.var_gravite.get()
        self.canva.configure(bg = self.couleur_2)
        self.lim_x_1 = (7/(self.diametre))*(self.diametre)
        self.lim_y_1 = (7/(self.diametre))*(self.diametre)
        self.lim_x_2 = self.largeur - (self.diametre) - ((7/(self.diametre))*(self.diametre))
        self.lim_y_2 = self.longueur - (self.diametre) - ((7/(self.diametre))*(self.diametre))
        self.after(10,self.actualite)

    def hasard(self):
        """Cette fonction va nous permettre de choisir des points au hasard pour le lancement de la boule """
        self.var_vitesse.set(random.randint(0,1000))
        self.var_gravite.set(random.randint(0,100))
        self.var_angle.set(random.randint(0,180))
        self.var_diametre.set(random.randint(0,400))
        self.var_rebond.set(random.randint(0,19))
    def hasard_bind(self,event):
        """Cette fonction va nous fait le bind pour la fonction hasard"""
        self.var_vitesse.set(random.randint(0,1000))
        self.var_gravite.set(random.randint(0,100))
        self.var_angle.set(random.randint(0,180))
        self.var_diametre.set(random.randint(0,400))
        self.var_rebond.set(random.randint(0,19))
    def placement_boule(self):
        """Cette fonction va nous permettre de placer notre boule là ou on le voudrait sur l'écran"""
        try:
            self.canva.delete(self.boule)
        except:
            pass
        finally:
            self.boule = self.canva.create_oval((self.boule_x+self.initiale_x),(self.boule_y+self.initiale_y),(self.boule_x+self.initiale_x+self.diametre),(self.boule_y+self.initiale_y+self.diametre),fill = self.couleur) 
        self.after(10,self.placement_boule)
    def debut(self):
        """Cette fonction va nous permettre de marquer le début de la simulation"""
        self.temps =  time()

    def reintialiser(self):
        """Cette fonction va nous permettre de réintialiser la partie"""
        self.initiale_x = int(self.lim_x_2 /2)
        self.initiale_y = int(self.lim_y_2)
        self.boule_x = 0
        self.boule_y = 0
        self.var_rebond.set(1)
        self.debut()
        self.vitesse = 0

    def reintialiser_bind(self,event):
        """Cette fonction va nous permettre de réintialiser la partie, la partie bind"""
        self.initiale_x = int(self.lim_x_2 /2)
        self.initiale_y = int(self.lim_y_2)
        self.boule_x = 0
        self.boule_y = 0
        self.var_rebond.set(1)
        self.debut()
        self.vitesse = 0
    

    def lancer(self):
        """Cette fonction va nous permettre de lancer la simulation"""
        self.pret = True
        self.gravite = 60 * self.var_gravite.get()
        self.vitesse = 30 * self.var_vitesse.get()
        self.angle =  math.degrees(math.radians(-self.var_angle.get())) #Le moins est ici parce qu'il y a changement de repère
        
        self.initiale_x = self.initiale_x + self.boule_x
        self.initiale_y = self.initiale_y + self.boule_y
        self.boule_x = 0
        self.boule_y = 0
        self.debut()

    def lancer_bind(self,event):
        """Cette fonction va nous permettre de lancer la simulation,partie bind"""
        self.pret = True
        self.gravite = 60 * self.var_gravite.get()
        self.vitesse = 30 * self.var_vitesse.get()
        self.angle =  math.degrees(math.radians(-self.var_angle.get())) #Le moins est ici parce qu'il y a changement de repère
        
        self.initiale_x = self.initiale_x + self.boule_x
        self.initiale_y = self.initiale_y + self.boule_y
        self.boule_x = 0
        self.boule_y = 0
        self.debut()


    def trajectoire(self):
        """Cette fonction va nous permettre de faire le mouvement de la balle"""
        if self.pret :
            if self.temps >0 and self.frame.winfo_height() >100:
                self.duree = time() - self.temps
                
                valeur_1 = math.cos(math.radians(self.angle))
                valeur_2 = math.sin(math.radians(self.angle))
                #ici, on définit une vitesse intermédiaire pour pouvoir faire le rebond
                self.vitesse_present = self.vitesse_initiale + self.vitesse

                self.boule_x = self.vitesse_present*valeur_1*self.duree
                self.boule_y = (0.5*self.gravite*(self.duree**2)) - (self.vitesse_present*valeur_2*self.duree)
                valeur_3 = self.vitesse_present                                   #En fait, j'ai mis des valeurs pour pouvoir vite me retrouver
                self.vitesse_x = valeur_3*valeur_1
                self.vitesse_y = (self.gravite*self.duree)-(valeur_3*valeur_2)
                self.vitesse_utile = math.sqrt(((self.vitesse_x)**2)+((self.vitesse_y)**2))
                
                # with open('cool.txt','+a') as fichier:
                #     fichier.write(str(f'vitesse :{self.vitesse_present:.2f} vitesse initiale : {self.vitesse_initiale} x = {self.boule_x+self.initiale_x:.2f}  y = {self.boule_y+self.initiale_y:.2f} angle = {self.angle:.2f} temps : {self.duree:.2f} pret : {self.pret}\n'))
            if self.boule_x + self.initiale_x < self.lim_x_1 :
                self.angle = self.oppose('x')
                self.initiale_x = self.lim_x_1
                self.initiale_y = self.boule_y + self.initiale_y
                self.boule_x = 0
                self.boule_y = 0
                self.vitesse_initiale = int((self.rebond/20)*self.vitesse_utile )
                self.vitesse = 0
                self.debut()
                
            if self.boule_x + self.initiale_x > self.lim_x_2 and self.lim_x_2 > 100:
                self.angle = self.oppose('x')
                self.initiale_x = self.lim_x_2
                self.initiale_y = self.boule_y + self.initiale_y
                self.boule_x = 0
                self.boule_y = 0
                self.vitesse_initiale = int((self.rebond/20)*self.vitesse_utile )
                self.vitesse = 0
                self.debut()

            if self.boule_y+self.initiale_y< self.lim_y_1:
                self.angle = self.oppose('y')
                self.debut()
                self.duree = 0
                self.initiale_y = self.lim_y_1
                self.initiale_x = self.initiale_x + self.boule_x
                self.boule_x = 0
                self.boule_y = 0
                self.vitesse_initiale = -int((self.rebond/20)*self.vitesse_utile )
                self.vitesse = 0
                
                
                
            if self.boule_y+self.initiale_y > self.lim_y_2 and self.lim_y_2 >100:
                self.angle = self.oppose('y')
                self.duree = 0
                self.debut()
                self.initiale_y = self.lim_y_2
                self.vitesse_initiale =  -int((self.rebond/20)*self.vitesse_utile )
                self.vitesse = 0
                self.initiale_x = self.initiale_x + self.boule_x
                self.boule_x = 0
                self.boule_y = 0
                self.debut()
                
            if self.temps == 0 and self.frame.winfo_height() >100:
                self.debut()
                            
        else:
            pass
        self.after(10,self.trajectoire)

    def oppose(self,axe):
        """Cette fonction va nous permettre de déterminer l'opposée d'un angle pour le changement d'axe """
        angle_actuelle = math.degrees(math.atan2(self.vitesse_y,self.vitesse_x))
        if axe =='x':
            # with open('cool.txt','+a') as f:
            #     f.write(f'x : {angle_actuelle} \n ')
            return angle_actuelle + 180
        if axe=='y':
            # with open('cool.txt','+a') as f:
            #     f.write(f'y : {angle_actuelle} \n ')
            return angle_actuelle + 180
        
    def toucher(self,event):
        """Cette fonction va nous permettre de déplacer la balle sur l'écran en se servant de la souris"""        
        if self.ok and event.x  <self.lim_x_2 + self.diametre/2  and event.x  > self.lim_x_1 + self.diametre/2 and event.y   < self.lim_y_2 + self.diametre/2  and event.y > self.lim_y_1 + self.diametre /2:
            self.frame.configure(cursor = 'fleur')
            self.initiale_x = int(event.x) - int(self.diametre/2)
            self.initiale_y = int(event.y) - int(self.diametre/2)
            self.boule_x = 0
            self.boule_y = 0 
            self.debut()
        elif self.ok and not (event.x  <self.lim_x_2 + self.diametre/2  and event.x  > self.lim_x_1 + self.diametre/2 and event.y   < self.lim_y_2 + self.diametre/2  and event.y > self.lim_y_1 + self.diametre /2):
            self.frame.configure(cursor = 'target')
            self.ok = False
            self.pret = True
            self.debut()
        

    
            
        
    def toucher_premier(self,event):
        """Cette fonction va nous permettre de mettre self.ok sur true"""
        if (int(self.boule_x+self.initiale_x) <= event.x <= int(self.boule_x+self.initiale_x+self.diametre))  and (int(self.boule_y+self.initiale_y) <= event.y <= int(self.boule_y+self.initiale_y+self.diametre)) :
            
            self.ok = True
            self.pret = False
            self.debut()
        
    def toucher_laisser(self,event):
        """Cette fonction va nous permettre de faire la partie laisser de la première fonction"""
        self.frame.configure(cursor = 'target')
        self.ok = False
        self.pret = True
        
        
    

    def choisir_couleur(self,event):
        """Cette fonction va nous permettre de choisir la couleur de la boule et de l'arrière_plan"""
        if (int(self.boule_x+self.initiale_x) <= event.x <= int(self.boule_x+self.initiale_x+self.diametre))  and (int(self.boule_y+self.initiale_y) <= event.y <= int(self.boule_y+self.initiale_y+self.diametre)) :
            couleur = colorchooser.askcolor(title = "Choisissez une couleur pour la boule")[1]
            if couleur:
                self.couleur = couleur
            else:
                pass
        else :
            couleur = colorchooser.askcolor(title = "Choissisez une couleur pour l'arrière plan")[1]
            if couleur:
                self.couleur_2 = couleur
            else:
                pass
    
    def choisir_couleur_1(self,event):
        """Cette fonction va nous permettre de choisir la couleur de la boule et de l'arrière_plan"""
        
        couleur = colorchooser.askcolor(title = "Choisissez une couleur pour la boule")[1]
        if couleur:
            self.couleur = couleur
        else:
            pass

    def choisir_couleur_2(self,event):
        """Cette fonction va nous permettre de choisir la couleur de la boule et de l'arrière_plan"""
        couleur = colorchooser.askcolor(title = "Choissisez une couleur pour l'arrière plan")[1]
        if couleur:
            self.couleur_2 = couleur
        else:
            pass
    
def chemin_fichier(path:str) -> str:
    """Cette fonction nous aide à connaître les vrais chemins d'accès d'un fichier"""
    try:
        chemin = sys._MEIPASS
    except:
        chemin = os.path.abspath('.')
    return os.path.join(chemin,path)       
    
        
#Ici, nous définissons notre application
class app(tk.Tk):
    """Cette classe va nous permettre de lancer notre environnement"""
    def __init__(self):
        super().__init__()

        self.title("Simulation d'environnement de gravité ")
        self.geometry('1000x600')
        self.iconbitmap(chemin_fichier('tof.ico'))
        
        self.page = gravite(self)
        self.page.place(relheight=1,relwidth = 1)
        self.protocol("WM_DELETE_WINDOW",self.fermer)
        self.mainloop()
    def fermer(self):
        """Cette fonction va nous permettre de montrer un message avant de fermer la fenêtre active"""
        message = messagebox.askokcancel("Environnement gravitationnel 2D ", "Fermer la fenêtre active")
        if message:
            self.quit()
        else:
            pass
app()
