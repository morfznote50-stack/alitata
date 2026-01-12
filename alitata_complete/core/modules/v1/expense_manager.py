"""
Expense Manager with AI Categorization

Uses configured LLM (default: Llama 70B via Groq) to auto-categorize expenses.
"""

from typing import Dict, Optional
from datetime import date
from decimal import Decimal
import logging

logger = logging.getLogger(__name__)


class ExpenseManager:
    """Expense management with AI categorization."""
    
    def __init__(self):
        self.llm = None
        logger.info("Expense Manager initialized")
    
    def _get_llm(self):
        """Lazy load LLM engine."""
        if not self.llm:
            from core.llm_engine import LLMEngine
            self.llm = LLMEngine()
        return self.llm
    
    async def create_expense(self, user_id, amount, category=None, description=None):
        """
        Create expense with AI categorization.
        
        If no category provided, uses LLM to categorize based on description.
        """
        
        if amount <= 0:
            raise ValueError("Amount must be positive")
        
        # Auto-categorize with AI
        if not category and description:
            llm = self._get_llm()
            
            prompt = f"""Categorize this expense into ONE category:
food, transport, shopping, entertainment, utilities, health, education, housing, other

Expense: {description}

Return ONLY the category name, nothing else."""
            
            try:
                category_response = await llm.chat(
                    message=prompt,
                    user_id=user_id,
                    temperature=0.3  # Low temp for consistent categorization
                )
                category = category_response.lower().strip()
                logger.info(f"🤖 AI categorized as: {category}")
            except Exception as e:
                logger.error(f"AI categorization failed: {e}")
                category = "other"
        
        # Create expense
        expense = {
            'id': f"exp_{hash(description or '') % 1000000}",
            'user_id': user_id,
            'amount': float(amount),
            'category': category or 'other',
            'description': description,
            'date': date.today().isoformat(),
            'created_at': date.today().isoformat()
        }
        
        logger.info(f"💰 Created expense: ${amount} ({category})")
        return expense
    
    async def get_expenses(self, user_id, limit=50):
        """Get user's expenses."""
        # In real app, query database
        return []
    
    async def get_summary(self, user_id):
        """Get spending summary."""
        expenses = await self.get_expenses(user_id)
        
        total = sum(e['amount'] for e in expenses)
        by_category = {}
        
        for exp in expenses:
            cat = exp['category']
            by_category[cat] = by_category.get(cat, 0) + exp['amount']
        
        return {
            'total': total,
            'count': len(expenses),
            'by_category': by_category
        }


if __name__ == '__main__':
    import asyncio
    
    async def test():
        manager = ExpenseManager()
        expense = await manager.create_expense(
            user_id="test",
            amount=Decimal('50'),
            description="Lunch at Whole Foods"
        )
        print(f"Created: {expense}")
    
    asyncio.run(test())
