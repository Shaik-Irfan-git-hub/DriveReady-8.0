from abc import ABC,abstractmethod
# only providers area---------------------
class Provider(ABC):
    @abstractmethod
    def provider_send(self,msg,mode):
        pass    
class AttachmentProvider(ABC):
    @abstractmethod
    def provider_send(self,msg,mode,attach_file):
        pass    
class ProviderA(Provider):
    def provider_send(self,msg,mode):
        # file=None
        return f'messgae: {msg} sent to {mode}'
class ProviderB(AttachmentProvider):
    def provider_send(self,msg,mode,attach_file=None):
        # raise ConnectionError(f'We are facing with some connection issue')
        if attach_file is None:
            return f'messgae: {msg} sent to {mode}'
        return f'message: {msg} \nwith an attachment: {attach_file} \nsent to {mode}'
class ProviderC(AttachmentProvider):
    def provider_send(self,msg,mode,attach_file=None):
        raise ConnectionError(f'We are facing with some connection issue')
#------------------------------------------------------------------------
# Attachments Area-------------------------------- 
# class Attachments(ABC):
#     @abstractmethod
#     def attach_file(self,file):
#         pass
# class CanAttach(Attachments):
#     def attach_file(self, file):
#         pass
# -----------------------------------------------------------
# class CanNotAttach(Attachments):
#     def attachment_file(self, file):
#         pass

# notifications Area--------------------------------------------------
class Notification(ABC):
    pass

class NotificationWithOutAttachment(Notification):
    @abstractmethod
    def send(self,msg):
        pass
class NotificationWithAttachment(Notification):
    @abstractmethod
    def send(self,msg,file):
        pass
    
class RetryNotifiction(Notification):
    def retry(self):
        pass
    # types......................................
class EmailNotification(NotificationWithAttachment,RetryNotifiction):
    def __init__(self,provider):
        self.provider=provider
    def send(self,msg,file=None):
        return self.provider.provider_send(msg,'email',file)

               
class SMSNotification(NotificationWithOutAttachment):
    def __init__(self,provider):
        self.provider=provider
    def send(self,msg):
        return self.provider.provider_send(msg,'SMS')
class PushNotification(NotificationWithOutAttachment):
    def __init__(self,provider):
        self.provider=provider
    def send(self,msg):
        return self.provider.provider_send(msg,'push')
class WhatsaapNotification(NotificationWithAttachment):
    def __init__(self,provider):
        self.provider=provider
    def send(self,msg,file=None):
        return self.provider.provider_send(msg,'Whatsaap',file)
class SlackNotification(NotificationWithAttachment):
    def __init__(self,provider):
        self.provider=provider
    def send(self,msg,file=None):
        return self.provider.provider_send(msg,'Slack',file)
    
# ----------------------------------------------------------------------

# sending notifiaction area................................................
def send_notification(notification:Notification,msg,provider:Provider,file=None):
    pro=provider()
    obj=notification(pro)
    if file is not None:
        if isinstance(obj,NotificationWithOutAttachment):
            return f'We are unable to send attchments please remove the attachment and try again without Attachment'
        elif isinstance(pro,Provider):
            return f'The provider can\'t handle the attachments please remove the attachment and try again without any attachment'
        else:
            return obj.send(msg,file)
    return obj.send(msg)
        
    
    
    
    
    
    
    


print(send_notification(SlackNotification,"3808 is your otp don't share it with any one",ProviderB,'iamge11.jpeg'),)

print(send_notification(SMSNotification, "3808 is your otp", ProviderB, 'image11.jpeg'))

print(send_notification(EmailNotification, "3808 is your otp", ProviderA, 'image11.jpeg'))


print(send_notification(SMSNotification, "3808 is your otp",ProviderB))

print(send_notification(SMSNotification, "3808 is your otp",ProviderA))

print(send_notification(SlackNotification,"3808 is your otp don't share it with any one",ProviderC,'iamge11.jpeg'),)