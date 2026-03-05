class Persona(object):
    def _init_(self,clave,nombre,edad):
        self.clave = clave
        self.nombre = nombre
        self.edad = edad
        
    def _str_(self):
        return self.clave + "" + self.nombre + "" +str(self.edad)