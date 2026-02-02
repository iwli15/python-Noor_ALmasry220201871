#!/usr/bin/python
# -*- coding: UTF-8 -*-
from CRS.Database import DbFacade

class DbConnection(object):
	def getUsername(self):
		return self.___username

	def setUsername(self, aUsername):
		"""@ReturnType void"""
		self.___username = aUsername

	def getPassword(self):
		return self.___password

	def setPassword(self, aPassword):
		"""@ReturnType void"""
		self.___password = aPassword

	def getDatabase_Name(self):
		return self.___database_Name

	def setDatabase_Name(self, aDatabase_Name):
		"""@ReturnType void"""
		self.___database_Name = aDatabase_Name

	def __init__(self):
		self.___username = None
		self.___password = None
		self.___database_Name = None
		self._aDbConnection = None
		# @AssociationType CRS.Database.DbFacade

