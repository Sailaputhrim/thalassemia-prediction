class ChatbotService:
    def get_answer(self, user_query):
        query = user_query.lower()
        if "what is thalassemia" in query:
            return "Thalassemia is a blood disorder passed down through families (inherited) in which the body makes an abnormal form or inadequate amount of hemoglobin."
        if "prevention" in query:
            return "Prevention includes carrier screening and genetic counseling before pregnancy."
        if "screening" in query:
            return "Carrier screening tests can determine if you or your partner carry the thalassemia gene."
        return "I'm sorry, I can only answer questions about thalassemia, prevention, and carrier screening."