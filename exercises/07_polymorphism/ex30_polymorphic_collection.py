"""
Exercise 30: Polymorphic Collection

Create a formatter hierarchy and a function that applies multiple formatters
to the same text.

Requirements:
    - TextFormatter with format(self, text) returning text unchanged
    - UpperFormatter(TextFormatter) with format returning text.upper()
    - TitleFormatter(TextFormatter) with format returning text.title()
    - Function format_all(formatters, text) that returns a list of
      each formatter.format(text) result

Example:
    >>> formatters = [TextFormatter(), UpperFormatter(), TitleFormatter()]
    >>> format_all(formatters, "hello world")
    ['hello world', 'HELLO WORLD', 'Hello World']
"""


# TODO: Define TextFormatter with format(self, text) returning text as-is
# TODO: Define UpperFormatter(TextFormatter) overriding format to return text.upper()
# TODO: Define TitleFormatter(TextFormatter) overriding format to return text.title()
# FIXME: Implement format_all(formatters, text) returning list of formatted results
