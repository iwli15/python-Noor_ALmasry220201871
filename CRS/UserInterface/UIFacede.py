#!/usr/bin/python
# -*- coding: UTF-8 -*-
from CRS.AppLogic import ALFacade
from CRS.Database import DbFacade
from CRS.UserInterface import BookEntryScreen

class UIFacede(object):
	def getAttribute(self):
		pass

	def setAttribute(self, aAttribute):
		"""@ReturnType void"""
		pass

	def __init__(self):
		self._uIFacade = None
		# @AssociationType CRS.AppLogic.ALFacade
		# @AssociationKind Aggregation
		self._dBFacade = None
		# @AssociationType CRS.Database.DbFacade
		self._anEntryScreen = None
		# @AssociationType CRS.UserInterface.BookEntryScreen

