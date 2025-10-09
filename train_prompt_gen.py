import random
import torch

def to_prob(probs):
    t1 = torch.Tensor(probs)
    r = t1 / t1.sum()
    nr = torch.cumsum(r, dim=0)
    return nr.tolist()

def value(lvl=0):
    b = [10, 5, 5, 1]
    d = [ 1, 1, 1 + lvl, 1]

    probs = to_prob([x / y for x, y in zip(b, d)])
    gens = [
        lambda lvl: f'<Literal edoal:type="&xsd;integer" edoal:string="[INTEGER]" />',
        lambda lvl: instexpr(lvl + 1),
        lambda lvl: attexpr(lvl + 1),
        lambda lvl: f'<Apply edoal:operator="[URI]"> <arguments rdf:parseType="Collection"> {" ".join([value(lvl + 1) for _ in range(random.randint(2, 3))])} </arguments> </Apply>'
    ]

    rv = random.random()

    for g, p in zip(gens, probs):
        if rv <= p:
            return g(lvl + 1)

def val(lvl=0):
    return f'<value> {value(lvl + 1)} </value>'

def instexpr(lvl=0):
    return f'<Instance rdf:about="[URI]" />'

def onatt(lvl=0):
    return f'<onAttribute> {attexpr(lvl + 1)} </onAttribute>'

def gtype(lvl=0):
    return f'<Datatype rdf:about="[URI]" />'

def typerest(lvl=0):
    return f'<datatype> {gtype(lvl + 1)} </datatype>'

def classrest(lvl=0):

    return f'<class> {classexpr(lvl + 1)} </class>'

def atclassrest(lvl=0):
    b = [10, 2, 2]
    d = [ 1, 1, 1]
    probs = to_prob([x / y for x, y in zip(b, d)])
    gens = [
        lambda lvl: f'<class> {classexpr(lvl + 1)} </class>',
        lambda lvl: f'<exists> {classexpr(lvl + 1)} </exists>',
        lambda lvl: f'<all> {classexpr(lvl + 1)} </all>'
    ]

    rv = random.random()

    for g, p in zip(gens, probs):
        if rv <= p:
            return g(lvl + 1)

def comp(lvl=0):
    return f'<comparator rdf:resource="[URI]" />'

def classconst(lvl=0):
    b = [10, 5, 5]
    d = [ 1, 1, 1]
    probs = to_prob([x / y for x, y in zip(b, d)])
    gens = [
        lambda lvl: f'<and rdf:parseType="Collection"> {" ".join([classexpr(lvl + 1) for _ in range(random.randint(2, 3))])} </and>',
        lambda lvl: f'<or rdf:parseType="Collection"> {" ".join([classexpr(lvl + 1) for _ in range(random.randint(2, 3))])} </or>',
        lambda lvl: f'<not> {classexpr(lvl + 1)} </not>'
    ]

    rv = random.random()

    for g, p in zip(gens, probs):
        if rv <= p:
            return g(lvl + 1)

def classexpr(lvl=0):

    b = [10, 5, 2, 5, 5, 2.5, 2.5]
    d = [ 1, 1 + lvl, 1 + lvl, 1 + lvl, 1 + lvl, 1 + lvl, 1 + lvl]

    probs = to_prob([x / y for x, y in zip(b, d)])
    gens = [
        lambda lvl: f'<Class rdf:about="[URI]"/>',
        lambda lvl: f'<Class> {" ".join([classconst(lvl + 1) for _ in range(random.randint(1, 3))])} </Class>',
        lambda lvl: f'<AttributeOccurenceRestriction> {onatt(lvl + 1)} {comp(lvl + 1)} <value><Literal edoal:type="&xsd;integer" edoal:string="[INTEGER]" /></value> </AttributeOccurenceRestriction>',
        lambda lvl: f'<AttributeDomainRestriction> {onatt(lvl + 1)} {atclassrest(lvl + 1)} </AttributeDomainRestriction>',
        lambda lvl: f'<AttributeTypeRestriction> {onatt(lvl + 1)} {typerest(lvl + 1)} </AttributeTypeRestriction>',
        lambda lvl: f'<AttributeValueRestriction> {onatt(lvl + 1)} {comp(lvl + 1)} {val(lvl + 1)} </AttributeValueRestriction>',
        lambda lvl: f'<AttributeValueRestriction> {onatt(lvl + 1)} {comp(lvl + 1)} <value>{instexpr(lvl + 1)}</value> </AttributeValueRestriction>'
    ]

    rv = random.random()

    for g, p in zip(gens, probs):
        if rv <= p:
            return g(lvl + 1)



def relconst(lvl=0):
    b = [20, 20, 10, 2, 5, 2, 2, 2]
    d = [ 1,  1,  1, 1, 1, 1, 1, 1]

    probs = to_prob([x / y for x, y in zip(b, d)])
    gens = [
        lambda lvl: f'<and rdf:parseType="Collection"> {" ".join([relexpr(lvl + 1) for _ in range(random.randint(2, 3))])} </and>',
        lambda lvl: f'<or rdf:parseType="Collection"> {" ".join([relexpr(lvl + 1) for _ in range(random.randint(2, 3))])} </or>',
        lambda lvl: f'<not> {relexpr(lvl + 1)} </not>',
        lambda lvl: f'<compose> {" ".join([relexpr(lvl + 1) for _ in range(random.randint(2, 3))])} {relexpr(lvl + 1)} </compose>',
        lambda lvl: f'<inverse> {relexpr(lvl + 1)} </inverse>',
        lambda lvl: f'<symmetric> {relexpr(lvl + 1)} </symmetric>',
        lambda lvl: f'<transitive> {relexpr(lvl + 1)} </transitive>',
        lambda lvl: f'<reflexive> {relexpr(lvl + 1)} </reflexive>'
    ]

    rv = random.random()

    for g, p in zip(gens, probs):
        if rv <= p:
            return g(lvl + 1)

def relexpr(lvl=0):
    b = [10, 1, 5, 5]
    d = [ 1, 1 + lvl, 1 + lvl, 1 + lvl]

    probs = to_prob([x / y for x, y in zip(b, d)])

    gens = [
        lambda lvl: f'<Relation rdf:about="[URI]"/>',
        lambda lvl: f'<Relation> {" ".join([relconst(lvl + 1) for _ in range(random.randint(1, 3))])} </Relation>',
        lambda lvl: f'<RelationDomainRestriction> {classrest(lvl + 1)} </RelationDomainRestriction>',
        lambda lvl: f'<RelationCoDomainRestriction> {typerest(lvl + 1)} </RelationCoDomainRestriction>'
    ]

    rv = random.random()

    for g, p in zip(gens, probs):
        if rv <= p:
            return g(lvl + 1)

def propconst(lvl=0):
    b = [10, 10, 5, 2]
    d = [ 1,  1, 1, 1]

    probs = to_prob([x / y for x, y in zip(b, d)])
    gens = [
        lambda lvl: f'<and rdf:parseType="Collection"> {" ".join([propexpr(lvl + 1) for _ in range(random.randint(2, 3))])} </and>',
        lambda lvl: f'<or rdf:parseType="Collection"> {" ".join([propexpr(lvl + 1) for _ in range(random.randint(2, 3))])} </or>',
        lambda lvl: f'<not> {propexpr(lvl + 1)} </not>',
        lambda lvl: f'<compose> {" ".join([relexpr(lvl + 1) for _ in range(random.randint(2, 3))])} {propexpr(lvl + 1)} </compose>'
    ]

    rv = random.random()

    for g, p in zip(gens, probs):
        if rv <= p:
            return g(lvl + 1)


def propexpr(lvl=0):
    b = [10, 5, 5, 2.5, 2.5]
    d = [ 1, 1 + lvl, 1 + lvl,   1 + lvl,   1 + lvl]

    probs = to_prob([x / y for x, y in zip(b, d)])
    gens = [
        lambda lvl: f'<Property rdf:about="[URI]"/>',
        lambda lvl: f'<Property> {" ".join([propconst(lvl + 1) for _ in range(random.randint(1, 3))])} </Property>',
        lambda lvl: f'<PropertyDomainRestriction> {classrest(lvl + 1)} </PropertyDomainRestriction>',
        lambda lvl: f'<PropertyTypeRestriction> {typerest(lvl + 1)} </PropertyTypeRestriction>',
        lambda lvl: f'<PropertyValueRestriction> {comp(lvl + 1)} {val(lvl + 1)} </PropertyValueRestriction>'
    ]

    rv = random.random()

    for g, p in zip(gens, probs):
        if rv <= p:
            return g(lvl + 1)


def attexpr(lvl=0):
    b = [5, 5]
    d = [1, 1]

    probs = to_prob([x / y for x, y in zip(b, d)])
    gens = [
        lambda lvl: propexpr(lvl + 1),
        lambda lvl: relexpr(lvl + 1),
    ]

    rv = random.random()

    for g, p in zip(gens, probs):
        if rv <= p:
            return g(lvl + 1)


def gen_corresp():
    lvl = 0
    b = [1, 20, 20, 5, 5, 1, 1]
    d = [1,  1,  1, 1, 1, 1, 1]

    probs = to_prob([x / y for x, y in zip(b, d)])
    gens = [
        lambda lvl: (instexpr(lvl), instexpr(lvl)),
        lambda lvl: (classexpr(lvl), classexpr(lvl)),
        lambda lvl: (attexpr(lvl), attexpr(lvl)),
        lambda lvl: (classexpr(lvl), attexpr(lvl)),
        lambda lvl: (attexpr(lvl), classexpr(lvl)),
        lambda lvl: (instexpr(lvl), classexpr(lvl)),
        lambda lvl: (classexpr(lvl), instexpr(lvl)),
    ]

    rv = random.random()
    res = None
    for g, p in zip(gens, probs):
        if rv <= p:
            res = g(lvl + 1)
            break

    e1, e2 = res


    return f'<Cell> <entity1> {e1} </entity1> <entity2> {e2} </entity2> </Cell>'

def prettify(xml):
    lvl = 0
    lines = []

    for l in xml.replace('>', '>\n').split('\n'):
        if len(l) == 0:
            continue
        t = l.strip()


        if t.startswith('</'):
            lvl -= 1
            lines.append(f'{2 * lvl * " "} {t}')

        elif t.endswith('/>'):
            lines.append(f'{2 * lvl * " "} {t}')

            pass
        else:
            lines.append(f'{2 * lvl * " "} {t}')

            lvl += 1

    return '\n'.join(lines)


tag_map = {
    'Cell': 'The correspondence between two entities in the source and target ontologies.',
    'entity1': 'The subgraph of entities in the source ontology equivalent to <entity2>.',
    'entity2': 'The subgraph of entities in the target ontology equivalent to <entity1>.',
    'Instance': 'An instance of a class in the ontology as a concrete entity. For example Earth is an instance of the class Planet.',
    'Class': 'A class representing a concept in the ontology. For example, Planet is a class representing the concept of planets.',
    'and': 'Entities can be constructed with logical operators. The and represents the intersection of the entities in the expression.',
    'or': 'Entities can be constructed with logical operators. The or represents the union of the entities in the expression.',
    'not': 'Entities can be constructed with logical operators. The not represents the negation of the entities in the expression.',
    'AttributeDomainRestriction': 'Restricts the values of relations to be in a particular class.',
    'AttributeTypeRestriction': 'Restricts the values of properties to be in a particular type.',
    'AttributeValueRestriction': 'Restricts the value of properties or relations to a particular value.',
    'AttributeOccurenceRestriction': 'Constrains the cardinality of a property or relation.',
    'Relation': 'Relations correspond to object properties in OWL.',
    'Property': 'Properties correspond to data properties in OWL.',
    'onAttribute': 'The attribute of a relation or property.',
    'comparator': 'Comparators have to be defined as specific URI, usually in the edoal namespace. They are currently described by: edoal:equals, edoal:lower-than, edoal:greater-than, the latter morally corresponding to the op:numeric-less-than and op:numeric-greater-than from the XQuery 1.0 and XPath 2.0 Functions and Operators recommendation.',
    'value': 'A value expression may be used in alignments for denoting an individual thing (not a class, a property, or a relation).',
    'datatype': 'The datatype of a property. For example, the datatype of the property hasAge is xsd:integer.',
    'Datatype': 'The datatype of a property. For example, the datatype of the property hasAge is xsd:integer.',
    'Literal': 'The literal value of a property. For example, the literal value of the property hasAge is 23.',
    'class': 'A class representing a concept in the ontology. For example, Planet is a class representing the concept of planets.',
    'RelationDomainRestriction': 'Restricts the domain of a relation to be in a particular class.',
    'RelationCoDomainRestriction': 'Restricts the co-domain of a relation to be in a particular type.',
    'exists': 'The exists operator is used to express that there exists at least one instance of a class that satisfies a certain condition.',
    'all': 'The all operator is used to express that all instances of a class satisfy a certain condition.',
    'PropertyDomainRestriction': 'Restricts the domain of a property to be in a particular class.',
    'PropertyTypeRestriction': 'Restricts the type of a property to be in a particular datatype.',
    'PropertyValueRestriction': 'Restricts the value of a property to a particular value.',
    'compose': 'The compose operator is used to express that two relations or properties can be composed to form a new relation or property.',
    'Apply': 'The apply operator is used to apply a function to a set of arguments.',
    'arguments': 'The arguments of the apply operator.',
    'symmetric': 'Denotes the symmetric closure of a relation (this is equivalent to or( p inverse( p ) )',
    'inverse': 'The inverse operator is used to express that a relation inverse.',
    'transitive': 'Denotes the transitive closure of a relation',
    'reflexive': 'Denotes the reflexive closure of a relation'
}


def gen_prompt():
    c = int(min(max(random.normalvariate(mu=3), 1), 6))

    tag_set = set()

    cors = []

    for _ in range(c):
        ed = gen_corresp()
        pretty = prettify(ed)
        cors.append(pretty)
        tags = set()

        for c in [x.strip() for x in pretty.split('\n')]:
            if c.startswith('</'):
                continue
            tags.add(c.split()[0].replace('<', '').replace('>', ''))

        tag_set.update(tags)

    header = '''You will produce training data to teach a ontology matcher to find similar entities between two ontologies. You will be given an XML template structure of an alignment containing multiple semantic correspondences between two subgraphs <entity1> and <entity2> from two different ontologies. Fill the template with entities to make the <entity1> semantically equivalent to <entity2> for all correspondences. Only change the placeholders [URI] with an entity of your choice and [INTEGER] with a number when it makes sense and keep the template as it is.
To solve this task, first you must create a fictional ontology to contextualize the entities that you will filled in all the placeholders. Then write the template with the entities you created. Remember to create diversity by not producing just straightforward correspondences, but some with synonyms, with different languages between source and target.

 Here is an explanation of all tags in the template you will receive:\n'''

    tags_prompt = []
    for t in tag_set:
        if t not in tag_map:
            raise Exception('Tag not found', t)
        tags_prompt.append(f'{t}: {tag_map[t]}')

    tags_text = '\n'.join(tags_prompt)
    jc = "\n".join(cors)
    return f'{header}\n{tags_text}\n\nHere is the template:\n\n{jc}'

