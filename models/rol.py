'''Esta clase permite generar el modelo para los tipos de rol'''
from sqlalchemy import Colum, Integer, String, Boolean, DateTime, Enum, Date
from sqlalchemy.orm import relationship
from config.db import Base

class Rol(Base)