import playwright.sync_api as s
o=s.Browser.new_context
def n(self,**k):k.setdefault('locale','pt-PT');return o(self,**k)
s.Browser.new_context=n
op=s.Browser.new_page
def m(self,**k):k.setdefault('locale','pt-PT');return op(self,**k)
s.Browser.new_page=m
ol=s.BrowserType.launch_persistent_context
def q(self,d,**k):k.setdefault('locale','pt-PT');return ol(self,d,**k)
s.BrowserType.launch_persistent_context=q
