import requests
import json
from datetime import datetime, timedelta

class CurrencyConverter:
    def __init__(self):
        self.usd_to_inr_rate = 83.0  
        self.last_update = None
        self.cache_duration = 3600  
        
    def get_exchange_rate(self):
        """Get current USD to INR exchange rate"""
        try:
           
            if (self.last_update and 
                datetime.now() - self.last_update < timedelta(seconds=self.cache_duration)):
                return self.usd_to_inr_rate
            
           
            response = requests.get(
                'https://api.exchangerate-api.com/v4/latest/USD',
                timeout=5
            )
            
            if response.status_code == 200:
                data = response.json()
                self.usd_to_inr_rate = data['rates']['INR']
                self.last_update = datetime.now()
                return self.usd_to_inr_rate
            else:
              
                return self.usd_to_inr_rate
                
        except Exception as e:
            print(f"Error fetching exchange rate: {e}")
           
            return self.usd_to_inr_rate
    
    def usd_to_inr(self, usd_amount):
        """Convert USD amount to INR"""
        rate = self.get_exchange_rate()
        inr_amount = usd_amount * rate
        return round(inr_amount, 2)
    
    def format_price_range(self, usd_range):
        """Convert USD price range to INR format"""
        if not usd_range or '$' not in usd_range:
            return usd_range
            
       
        import re
        numbers = re.findall(r'\$(\d+)', usd_range)
        
        if len(numbers) == 1:
          
            inr_price = self.usd_to_inr(int(numbers[0]))
            return f"₹{inr_price:,.0f}"
        elif len(numbers) == 2:
           
            inr_low = self.usd_to_inr(int(numbers[0]))
            inr_high = self.usd_to_inr(int(numbers[1]))
            return f"₹{inr_low:,.0f}-{inr_high:,.0f}"
        else:
           
            inr_low = self.usd_to_inr(int(numbers[0]))
            inr_high = self.usd_to_inr(int(numbers[1]))
            return f"₹{inr_low:,.0f}-{inr_high:,.0f}"
    
    def get_currency_symbol(self):
        """Get the currency symbol for display"""
        return "₹"


converter = CurrencyConverter()
