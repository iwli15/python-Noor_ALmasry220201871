#!/usr/bin/python
# -*- coding: UTF-8 -*-
from CRS.UserInterface import UIFacede
from CRS.Database import DbFacade
from CRS.AppLogic import BorrowManager
from CRS.AppLogic import BookManager
from CRS.AppLogic import MembersManager
from CRS.AppLogic import ReturnManger

class ALFacade(UIFacede):
	def getId(self):
		return self.___id

	def setId(self, aId):
		"""@ReturnType void"""
		self.___id = aId

	def getNa(self):
		return self.___na

	def setNa(self, aNa):
		"""@ReturnType void"""
		self.___na = aNa

	def __init__(self):
		self.___id = None
		self.___na = None
		self._uIFacade = None
		# @AssociationType CRS.UserInterface.UIFacede
		self._dbFacade = None
		# @AssociationType CRS.Database.DbFacade
		# @AssociationKind Aggregation
		self._aBorrowManager = None
		# @AssociationType CRS.AppLogic.BorrowManager
		# @AssociationKind Aggregation
		self._aBookManager = None
		# @AssociationType CRS.AppLogic.BookManager
		# @AssociationKind Aggregation
		self._aMemberManager = None
		# @AssociationType CRS.AppLogic.MembersManager
		# @AssociationKind Aggregation
		self._aReturnManageer = None
		# @AssociationType CRS.AppLogic.ReturnManger
		# @AssociationKind Aggregation

