"""
© 2025 Mulaijm Ali. All rights reserved.
Author: Mulaijm Ali
"""
import graphene

class Query(graphene.ObjectType):
    hello = graphene.String(name=graphene.String(default_value="stranger"))

    def resolve_hello(self, info, name):
        return f"Hello, {name}!"

class Mutation( graphene.ObjectType):
    reverse = graphene.String(text=graphene.String())

    def resolve_reverse(self, info, text):
        return text[::-1]

schema = graphene.Schema(query=Query, mutation=Mutation)