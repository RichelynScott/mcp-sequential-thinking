"""Bullet point summary generation for sequential thinking."""

import re
from typing import List, Dict, Any, Optional
from datetime import datetime

from .models import ThoughtData, ThoughtStage


class BulletSummaryGenerator:
    """Generate bullet point summaries from sequential thoughts."""
    
    def __init__(self):
        self.summary_frequency = 3  # Show summary every N thoughts
        
    def extract_key_points(self, thought: ThoughtData) -> List[str]:
        """Extract 3-5 key bullet points from thought content.
        
        Args:
            thought: ThoughtData object to analyze
            
        Returns:
            List of key points (max 3)
        """
        key_points = []
        content = thought.thought
        lines = content.split('\n')
        
        # Look for structured content
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Check for numbered points (1., 2., etc.)
            if re.match(r'^\d+\.?\s', line):
                point = re.sub(r'^\d+\.?\s*', '', line).strip()
                if point:
                    key_points.append(point)
                    
            # Check for bullet points (-, *, •)
            elif re.match(r'^[-*•]\s', line):
                point = re.sub(r'^[-*•]\s*', '', line).strip()
                if point:
                    key_points.append(point)
                    
            # Check for key phrases
            elif any(marker in line.lower() for marker in [
                'therefore', 'conclusion:', 'decision:', 'key insight:',
                'important:', 'note:', 'result:', 'finding:'
            ]):
                key_points.append(line)
        
        # If no structured points found, extract first meaningful sentence
        if not key_points and content:
            sentences = re.split(r'[.!?]+', content)
            for sentence in sentences:
                sentence = sentence.strip()
                if len(sentence) > 20:  # Meaningful length
                    key_points.append(
                        sentence[:100] + ('...' if len(sentence) > 100 else '')
                    )
                    break
        
        # Limit to 3 points and truncate if needed
        return [self._truncate_point(p) for p in key_points[:3]]
    
    def _truncate_point(self, point: str, max_length: int = 80) -> str:
        """Truncate a bullet point to max length."""
        if len(point) <= max_length:
            return point
        return point[:max_length - 3] + '...'
    
    def determine_direction(self, thought: ThoughtData) -> str:
        """Determine the direction/intent of the current thought.
        
        Args:
            thought: ThoughtData object to analyze
            
        Returns:
            String describing the thought direction
        """
        content_lower = thought.thought.lower()
        stage = thought.stage
        
        # Stage-based directions
        stage_directions = {
            ThoughtStage.PROBLEM_DEFINITION: "Defining the problem",
            ThoughtStage.RESEARCH: "Researching context",
            ThoughtStage.ANALYSIS: "Analyzing details",
            ThoughtStage.SYNTHESIS: "Synthesizing insights",
            ThoughtStage.CONCLUSION: "Reaching conclusions"
        }
        
        # Content-based refinements
        if 'explore' in content_lower or 'investigate' in content_lower:
            return "Exploring new approach"
        elif 'revise' in content_lower or 'reconsider' in content_lower:
            return "Revising strategy"
        elif 'challenge' in content_lower or 'question' in content_lower:
            return "Challenging assumptions"
        elif 'combine' in content_lower or 'integrate' in content_lower:
            return "Integrating insights"
        elif thought.thought_number == 1:
            return "Initial assessment"
        else:
            return stage_directions.get(stage, "Developing solution")
    
    def generate_progress_summary(self, thoughts: List[ThoughtData]) -> Dict[str, Any]:
        """Generate a formatted progress summary with bullet points.
        
        Args:
            thoughts: List of recent ThoughtData objects
            
        Returns:
            Dictionary containing summary data
        """
        if not thoughts:
            return {
                "summary_text": "No thoughts to summarize yet.",
                "progress_percentage": 0,
                "thought_summaries": []
            }
        
        latest_thought = thoughts[-1]
        progress_percentage = (
            (latest_thought.thought_number / latest_thought.total_thoughts) * 100
            if latest_thought.total_thoughts > 0
            else 0
        )
        
        thought_summaries = []
        for thought in thoughts[-3:]:  # Last 3 thoughts
            summary = {
                "number": thought.thought_number,
                "stage": thought.stage.value,
                "direction": self.determine_direction(thought),
                "key_points": self.extract_key_points(thought),
                "tags": thought.tags[:3] if thought.tags else []
            }
            thought_summaries.append(summary)
        
        # Generate formatted text summary
        summary_lines = ["💭 Sequential Thinking Progress:\n"]
        
        for summary in thought_summaries:
            summary_lines.append(
                f"\n• Thought {summary['number']}: {summary['direction']}"
            )
            if summary['key_points']:
                key_point = summary['key_points'][0]
                summary_lines.append(f"  Key: {key_point}")
            if summary['tags']:
                summary_lines.append(f"  Tags: {', '.join(summary['tags'])}")
        
        summary_lines.append(f"\n📈 Progress: {progress_percentage:.0f}% complete")
        
        # Add stage distribution
        stage_counts = {}
        for thought in thoughts:
            stage = thought.stage.value
            stage_counts[stage] = stage_counts.get(stage, 0) + 1
        
        if len(stage_counts) > 1:
            summary_lines.append("\n📊 Stage Distribution:")
            for stage, count in stage_counts.items():
                percentage = (count / len(thoughts)) * 100
                summary_lines.append(f"  • {stage}: {percentage:.0f}%")
        
        return {
            "summary_text": "\n".join(summary_lines),
            "progress_percentage": progress_percentage,
            "thought_summaries": thought_summaries,
            "stage_distribution": stage_counts
        }
    
    def should_show_summary(self, thought_number: int, total_thoughts: int) -> bool:
        """Determine if a summary should be shown after this thought.
        
        Args:
            thought_number: Current thought number
            total_thoughts: Total expected thoughts
            
        Returns:
            True if summary should be shown
        """
        # Show summary every N thoughts or at completion
        return (
            thought_number % self.summary_frequency == 0 or
            thought_number == total_thoughts
        )
    
    def format_for_console(self, summary: Dict[str, Any]) -> str:
        """Format summary for console output with colors.
        
        Args:
            summary: Summary dictionary from generate_progress_summary
            
        Returns:
            Formatted string for console display
        """
        # Note: This returns plain text, but the server can add colors
        return summary.get("summary_text", "")
    
    def format_for_export(self, thoughts: List[ThoughtData]) -> str:
        """Format all thoughts with summaries for export.
        
        Args:
            thoughts: All ThoughtData objects
            
        Returns:
            Markdown-formatted export string
        """
        lines = ["# Sequential Thinking Session\n"]
        lines.append(f"Generated: {datetime.now().isoformat()}\n")
        lines.append(f"Total Thoughts: {len(thoughts)}\n")
        
        # Overall summary
        if thoughts:
            overall_summary = self.generate_progress_summary(thoughts)
            lines.append("\n## Overall Summary\n")
            lines.append(overall_summary["summary_text"])
        
        # Detailed thoughts
        lines.append("\n## Detailed Thoughts\n")
        
        for i, thought in enumerate(thoughts, 1):
            lines.append(f"\n### Thought {thought.thought_number}/{thought.total_thoughts}")
            lines.append(f"**Stage**: {thought.stage.value}")
            lines.append(f"**Direction**: {self.determine_direction(thought)}")
            
            if thought.tags:
                lines.append(f"**Tags**: {', '.join(thought.tags)}")
            
            lines.append(f"\n{thought.thought}\n")
            
            # Add bullet summary every N thoughts
            if self.should_show_summary(i, len(thoughts)):
                recent_thoughts = thoughts[max(0, i-3):i]
                summary = self.generate_progress_summary(recent_thoughts)
                lines.append("\n---")
                lines.append(summary["summary_text"])
                lines.append("---\n")
        
        return "\n".join(lines)