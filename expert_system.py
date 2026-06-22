from engine.inference_engine import InferenceEngine

class RecruitmentExpertSystem:
    def __init__(self):
        """
        Initializes the recruitment expert system layer.
        Links with the Inference Engine pointing to our local rules.json knowledge base.
        """
        self.engine = InferenceEngine("knowledge_base/rules.json")

    def evaluate(self, years_experience, has_degree, technical_score):
        """
        Converts raw numerical and boolean inputs into qualitative symbolic representations
        and executes the forward chaining inference engine.
        """
        # 1. Discretization of Experience (Years of Experience -> Symbol)
        if years_experience >= 5:
            experience_symbol = "high"
        elif years_experience >= 2:
            experience_symbol = "medium"
        else:
            experience_symbol = "low"

        # 2. Discretization of Academic Qualification (Degree Status -> Symbol)
        degree_symbol = "yes" if has_degree else "no"

        # 3. Discretization of Technical Test Score (Test Score % -> Symbol)
        if technical_score >= 85:
            test_symbol = "excellent"
        elif technical_score >= 50:
            test_symbol = "average"
        else:
            test_symbol = "poor"

        # Construct the asserted facts dictionary (Working Memory)
        facts = {
            "experience": experience_symbol,
            "degree": degree_symbol,
            "test_score": test_symbol
        }

        # Run and return the result from the Forward Chaining Inference Engine
        return self.engine.infer(facts)