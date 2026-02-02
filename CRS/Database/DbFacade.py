	#!/usr/bin/python
# -*- coding: UTF-8 -*-
from CRS.UserInterface import UIFacede
from CRS.AppLogic import ALFacade
from CRS.Database import DbConnection

class DbFacade(object):
	def __init__(self):
		self._dBFacade = None
		# @AssociationType CRS.UserInterface.UIFacede
		self._dbFacade = None
		# @AssociationType CRS.AppLogic.ALFacade
		self._aDbConnection = None
		# @AssociationType CRS.Database.DbConnection

