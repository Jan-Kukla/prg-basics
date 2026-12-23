class TV:
    def __init__(self):
        self.is_on = False
        self.chanel_no = 1
        self.channels = []
        self.loud = 0

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def show_status(self):
        if self.is_on:
            if len(self.channels)<self.chanel_no:
                return f'TV is on, channel {self.chanel_no} loud - {self.loud}'
            else:
                return f'TV is on, channel {self.chanel_no} ({self.channels[self.chanel_no - 1]}) loud - {self.loud}'
        else:
            return "TV is off"

    def set_channel(self,new_channel_no):
        self.chanel_no = new_channel_no

    def set_channels(self,channels_list):
        self.channels = channels_list

    def show_channels(self):
        print(self.channels)

    def podglosnij(self):
        if self.loud < 10:
            self.loud += 1

    def przycisz(self):
        if self.loud > 0:
            self.loud -= 1