# Joseph Parada
# Professor Gorup
# COSC 1437
# October 23rd 2026
#
# Programming Assignment Reflection
#
# A. I created a class named FundRequest class that allows community members to request funds,
# which could be used to help improve the community. It is a ServiceRequest because it is a
# subclass of ServiceRequest, meaning it inherits its attributes and methods.
#
# B. One method I overrode was get_summary(). I did this for each subclass that inherited it from
# ServiceRequest and the behavior that changed was the output because we had different
# attributes for each. For example, TechnologyRequest had devices, FacilitiesRequest had location,
# etc.
#
# C.
#
# experiment = [techReq1, facEiq2, fundReq]
# for req in experiment:
#     print(req.get_summary())
#
# I chose this statement because Python determined the version of get_summary() to execute
# because we can override methods. Inside each subclass, although we inherit attributes and
# methods from the superclass, ultimately what is written within the subclass for that object's
# method will be used. Ultimately, this is a clear example of polymorphism, or dynamic binding,
# which allows Python to determine which get_summary() to use, based on the class of the object
# at runtime.
#
# D. Just as I had mentioned in question C, the experiment aka the statement I pasted demonstrated
# polymorphism.