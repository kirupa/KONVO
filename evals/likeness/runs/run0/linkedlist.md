# Linked lists

If you've worked with arrays for a while, you've probably used `unshift` to put something at the front of one. It looks like one tiny operation. Behind the scenes, every item already in the array has to slide over by one spot to make room for the newcomer. With five items, nobody notices. With five hundred thousand items, it starts to add up, and it adds up again every single time we do it.

Arrays aren't the only way to keep a bunch of items in order, though. In this article, we'll look at a different arrangement where adding or removing an item at the front takes the same small amount of work no matter how many items we have. We'll build one from scratch in JavaScript, and we'll figure out when it's worth reaching for instead of a plain old array.

Onwards!

## The waitlist at Remy's

Remy runs the host stand at a busy restaurant. When the dining room is full, waiting guests sit in a row of numbered chairs along the wall. Whoever is in chair 0 gets the next table, whoever is in chair 1 is after them, and so on.

Right now, three guests are waiting, and this is what the wall of chairs looks like:

[Diagram: a row of five numbered chairs along a wall, labeled 0 through 4. Priya sits in chair 0, Marcus in chair 1, Tomás in chair 2. Chairs 3 and 4 are empty. Remy stands at a host stand on the left with a clipboard. Alt: three guests named Priya, Marcus, and Tomás sitting in numbered chairs 0, 1, and 2, with two empty chairs after them.]

This setup is an array. The chairs sit side by side, each one has a number, and the guests are stored in order. It has one really nice property. If Remy wants to know who is in chair 2, he doesn't have to ask anybody. He just looks at chair 2 and sees Tomás. It doesn't matter if there are 3 guests or 300, because looking at a numbered chair takes the same amount of effort either way.

Things get less pleasant when the line changes anywhere other than the end. Let's say a guest named Dev walks in with a reservation, so Remy needs to put Dev at the front of the line. Chair 0 is taken. To free it up, Tomás moves to chair 3, Marcus moves to chair 2, and Priya moves to chair 1. Only then can Dev sit down in chair 0:

[Diagram: the same row of chairs. Curved arrows show Tomás moving from chair 2 to 3, Marcus from 1 to 2, and Priya from 0 to 1, with each arrow numbered 1, 2, 3 in the order the moves happen. Dev stands next to chair 0, waiting for it to be empty. Alt: three guests each shifting one chair to the right so Dev can take chair 0.]

That's three people standing up and moving just so one person can sit down. Removing someone from the front or the middle has the same problem in reverse. If Priya leaves, everybody behind her has to scoot up a chair to close the gap. This is exactly what `unshift`, `shift`, and `splice` do to an array: the work grows with the number of items that need to slide over.

So, what if nobody had to move at all? Before reading on, take a few seconds and think about how Remy could keep track of who is next without assigning anybody to a fixed chair.

## A waitlist where nobody moves

Here is a different way Remy could run his waitlist. There are no numbered chairs anymore. When guests arrive, they sit wherever there's room in the lobby. Some are on the bench by the door, some are by the fish tank, and one is leaning against the coat rack.

To keep the order straight, each guest remembers exactly one thing: the name of the guest who comes after them. Priya remembers that Marcus is after her. Marcus remembers that Tomás is after him. Tomás is the last guest, so he remembers "nobody." Remy, for his part, only remembers one name, and that is the name of the first guest in line, Priya.

This is what our lobby looks like with this arrangement:

[Diagram: a top-down view of a restaurant lobby. Priya sits on a bench near the door, Marcus sits by a fish tank on the far side, and Tomás leans against a coat rack in the corner. Each guest has a small speech bubble: Priya's says "Marcus is after me," Marcus's says "Tomás is after me," and Tomás's says "Nobody is after me." Remy stands at the host stand with a clipboard that says "First: Priya." Alt: three guests scattered around a lobby, each remembering only the name of the guest after them, and the host remembering only the first guest.]

This sounds like a terrible way to run a restaurant. Remy has no idea where most of his guests are sitting, and he has no list of names in front of him:

[Levity: Remy proudly holding up a clipboard with exactly one name on it, "Priya," while a coworker stares at him in disbelief. Alt: a host showing off a clipboard that only lists one guest, while a coworker looks horrified.]

As it turns out, that one name is enough. If Remy needs the second guest, he asks Priya, and she says Marcus. If he needs the third guest, he asks Marcus, and Marcus says Tomás. When he gets to Tomás and hears "nobody," he knows he has reached the end of the line. The order of the whole line is stored in the little notes that each guest carries around, and no guest ever needs to know where anyone else is sitting.

This way of storing items in order, where each item knows only the item that comes after it and we hold on to just the first item, has a name. It's called a **linked list**.

The pieces of a linked list have names too. We'll use them for the rest of the article, so it's worth matching them up with Remy's lobby:

- Each guest, together with the note they carry, is a **node**. A node holds a value (the guest's name) and a reference to the next node.
- The note that says who comes next is the **next** reference (aka the pointer or the link).
- The first node, the one Remy remembers, is the **head**.
- The last node is the **tail**. Its next reference points to `null`, which is how JavaScript says "nobody."

If we take away the lobby furniture and draw only the nodes and their next references, our waitlist looks like this:

[Diagram: three rectangular boxes in a horizontal row. Each box is split into two halves. The left half holds the value ("Priya," "Marcus," "Tomás") and the right half holds a dot with an arrow coming out of it. Priya's arrow points to Marcus's box, Marcus's arrow points to Tomás's box, and Tomás's arrow points to the word "null." A label "head" with an arrow points at Priya's box. Alt: a linked list of three nodes, Priya to Marcus to Tomás to null, with the head pointing at Priya.]

This box-and-arrow drawing is the one you'll see in almost every explanation of linked lists. We'll keep using it, and we'll keep adding to it as Remy's evening gets busier.

## Walking the line

Before we change anything, there is one detail about our diagrams that we should be upfront about. In our diagrams, we see every node and every arrow at once. That bird's-eye view is a luxury only we have. Remy can't see the whole line. All he knows is the head, Priya, and everything else he has to learn by asking.

This means that if Remy wants to find Tomás, he can't jump straight to him. He has to start at the head and follow the arrows one at a time:

[Diagram: the same three-node linked list. The Priya box is highlighted with a "1" badge, the arrow from Priya to Marcus is highlighted with a "2" badge on the Marcus box, and the arrow from Marcus to Tomás is highlighted with a "3" badge on the Tomás box. A small magnifying glass sits next to the Tomás box with a check mark. Alt: following the next references from Priya to Marcus to Tomás, in three steps, to find Tomás.]

Following the next references from the head to the end like this is called **traversing** (aka walking) the list. It's the one move we'll use in almost every operation, so it's worth getting comfortable with it. We start with whatever the head points to. We look at the current node. If it isn't the one we want, we move to whatever its next reference points to. We keep going until we either find what we're looking for or we hit `null`.

What's noteworthy is how this compares to the chairs. With the array, Remy could look at chair 2 directly. With the linked list, getting to the third guest takes three steps, and getting to the three-hundredth guest takes three hundred steps. That is the price we pay for letting everyone sit wherever they want, and we'll see whether it was worth it in a moment.

## Adding people to the line

The evening is picking up, and three new guests are about to arrive. Our starting point is the same three-node list from before: Priya, then Marcus, then Tomás, then `null`.

### Step 1: Dev joins at the front

Dev arrives with a reservation, so he goes to the front of the line. With the chairs, this meant everybody had to get up and move. With the linked list, Remy has two small things to do:

1. Tell Dev that Priya is after him. Dev's next reference now points to Priya's node.
2. Update his clipboard so the head is Dev instead of Priya.

That's it. Priya, Marcus, and Tomás don't move, and their notes don't change. This is what the list looks like after Dev joins:

[Diagram: the same three-node list, Priya to Marcus to Tomás to null, unchanged. A new box for Dev sits to the left of Priya, drawn in green to show it's new. Dev's arrow points to Priya. The "head" label now points at Dev, and a faded, crossed-out "head" label still hovers over Priya to show where it used to point. Alt: Dev added to the front of the list, with the head moved from Priya to Dev and nothing else changed.]

It doesn't matter whether there are 3 guests behind Dev or 3,000. The work is always the same two changes. Compare that to the chairs, where every guest had to stand up and move one seat over.

### Step 2: Gwen joins at the end

A few minutes later, Gwen walks in without a reservation, so she goes to the back of the line. Remy knows the head, but he doesn't know who's last. To find out, he has to walk the line: Dev, then Priya, then Marcus, then Tomás. Tomás says "nobody," so Tomás is the last guest. Remy tells Tomás that Gwen is after him, and Gwen remembers "nobody":

[Diagram: the list Dev to Priya to Marcus to Tomás, with faint numbered footprints (1 through 4) walking along the arrows from Dev to Tomás. Tomás's arrow, which used to point at null, now points at a new green box labeled Gwen. Gwen's arrow points to null. Alt: walking from Dev to Tomás to find the end, then attaching Gwen after Tomás.]

The actual attaching was easy, since only Tomás's note changed. What took time was finding Tomás, because Remy had to walk past every guest to get to him. With five guests, the walk is short. With five thousand guests, Remy would be walking all night just to add one person to the end.

The fix is for Remy to write down one more name on his clipboard. Along with the first guest, he also keeps track of the last guest. With that second name in hand, adding to the end becomes as quick as adding to the front. Remy goes straight to the last guest, attaches the new person, and updates his clipboard to point at the new last guest:

[Diagram: the five-node list Dev to Priya to Marcus to Tomás to Gwen to null. A "head" label points at Dev and a new "tail" label points at Gwen. Alt: the same linked list now tracking both the head, Dev, and the tail, Gwen.]

Keeping a reference to the tail is such a common improvement that the code we write later in this article will include it from the start.

### Step 3: Lena joins in the middle

Lena called ahead earlier but got stuck in traffic. Remy promised her a spot right after Marcus, so she needs to go into the middle of the line. Remy walks the line until he reaches Marcus, and then he makes two changes:

1. Tell Lena that whoever is currently after Marcus (Tomás) is now after her. Lena's next reference points to Tomás.
2. Tell Marcus that Lena is now after him. Marcus's next reference points to Lena.

After those two changes, our list looks like this:

[Diagram: the list Dev to Priya to Marcus to Lena to Tomás to Gwen to null. Lena's box is green. The old arrow from Marcus directly to Tomás is shown faded and crossed out. A new arrow goes from Marcus to Lena, and another new arrow goes from Lena to Tomás. Head points at Dev, tail points at Gwen. Alt: Lena inserted between Marcus and Tomás by updating two next references.]

Tomás and Gwen didn't move, and nobody shuffled seats. Only two notes changed. The walk to find Marcus still costs us some steps, but once we have Marcus, the insertion itself is just as quick as adding to the front.

## The order of those two changes matters

There's one more detail in Step 3 that is easy to miss. What would happen if Remy did those two changes in the opposite order?

Let's say Remy tells Marcus "Lena is after you" first. Marcus forgets about Tomás and remembers Lena instead. Then Remy turns to Lena to tell her who's after her and... he has no idea. The only person who knew that Tomás came after Marcus was Marcus, and Marcus just replaced that note with Lena. Remy can't see the lobby, remember? Nobody in the line knows Tomás or Gwen exist anymore:

[Diagram: the list Dev to Priya to Marcus to Lena, with Lena's arrow pointing to a question mark. Off to the side, disconnected and drawn in gray, are the Tomás and Gwen boxes, still linked to each other and to null, but with nothing pointing at them. Alt: inserting in the wrong order cuts off Tomás and Gwen from the rest of the list.]

In code, this is a real bug, and it's an easy one to write. Once nothing points at a node, our program has no way to get back to it. The nodes for Tomás and Gwen are still in memory for a moment, but they are unreachable, and JavaScript's garbage collector will eventually clean them up. Poor Tomás and Gwen:

[Levity: Tomás and Gwen sitting alone by the coat rack at closing time, holding restaurant pagers that never buzzed, while the staff stacks chairs around them. Alt: two forgotten guests still waiting with silent pagers as the restaurant closes for the night.]

The rule to remember is to always connect the new node to the rest of the list first, and only then point the earlier node at the new node. That way, there's never a moment where we've lost track of anybody.

## Removing people from the line

Marcus has been waiting a while, and he decides to go get tacos from the truck across the street instead. Remy needs to take Marcus out of the line.

To remove Marcus, Remy needs to change the note of the guest *before* Marcus, which is Priya. Priya currently remembers Marcus. Remy tells Priya to remember whoever Marcus remembers, which is Lena. That one change is the whole removal:

[Diagram: the list Dev to Priya to Marcus to Lena to Tomás to Gwen to null. A new arrow curves from Priya over the top of Marcus and lands on Lena. Marcus's box is grayed out with a small taco icon next to it, and the old arrow from Priya to Marcus is faded and crossed out. Head points at Dev, tail points at Gwen. Alt: Marcus removed by pointing Priya's next reference directly at Lena.]

Nobody else moves. Once nothing points to Marcus, he isn't part of the list anymore, even though his node may still exist in memory until the garbage collector gets around to it.

There's one catch, and it's the same catch we keep running into. Each guest only knows who is *after* them. Nobody remembers who is before them. So, to find Priya, Remy has to start at the head and walk forward, checking each guest to see if the next one is Marcus. That walk is where all of the time goes.

Removing the very first guest is a special case, and it's a happy one. If Dev leaves, there's nobody before him to update. Remy just changes his clipboard so the head is whoever Dev remembered, which is Priya. That takes the same tiny amount of work no matter how long the line is.

After Marcus leaves, our waitlist is Dev, Priya, Lena, Tomás, and Gwen. Take a mental snapshot of that order, because the code we write next should produce exactly the same line.

## What this looks like in memory

Our lobby picture is a lot closer to what happens in a computer than it might seem. When we create an array, JavaScript engines try hard to store its items in one continuous block of memory, just like the row of numbered chairs. When we create the nodes of a linked list, each node is its own little object, and it lives wherever there happened to be free memory at the moment we created it.

If we lay out both of them as memory addresses, they look like this:

[Diagram: two panels side by side. The left panel, labeled "Array," shows five memory slots in a row with consecutive addresses 1000, 1008, 1016, 1024, 1032, holding Dev, Priya, Lena, Tomás, and Gwen. The right panel, labeled "Linked list," shows a grid of memory with five scattered boxes at addresses 4210, 1730, 9922, 3050, and 6684. Each box holds a name and the address of the next box, with arrows connecting Dev to Priya to Lena to Tomás to Gwen, and Gwen's box holding null. Alt: an array stored in one continuous block of memory compared to linked list nodes scattered across memory and connected by addresses.]

The addresses in that diagram are made up, but the shapes are accurate. The array can find any item with a little math: start address plus position times slot size. The linked list has no such shortcut, so the only way to find a node is to follow the addresses from the head. This is the bird's-eye view versus Remy's view again, just written in numbers instead of guests.

## The code

What we just did was walk through every basic operation a linked list supports: traversing, adding to the front, adding to the end, inserting in the middle, and removing. We did all of it by changing one or two next references at a time while nobody else moved. Now that we've seen how a linked list works visually, it's time to go one level deeper and look at the code that brings all of this to life!

### The node

We'll start with the smallest piece. A node holds a value and a reference to the next node. When a node is first created, it isn't connected to anything, so `next` starts out as `null`:

```javascript
class Node {
  constructor(value) {
    this.value = value;
    this.next = null;
  }
}
```

That's the entire guest-with-a-note from our lobby.

### The list

The list itself is Remy's clipboard. It keeps track of the head, the tail, and how many nodes we have. Here is the full implementation, and we'll walk through each method right after:

```javascript
class LinkedList {
  constructor() {
    this.head = null;
    this.tail = null;
    this.length = 0;
  }

  addFirst(value) {
    const node = new Node(value);
    node.next = this.head;
    this.head = node;

    if (this.tail === null) {
      this.tail = node;
    }

    this.length++;
    return node;
  }

  addLast(value) {
    const node = new Node(value);

    if (this.head === null) {
      this.head = node;
      this.tail = node;
    } else {
      this.tail.next = node;
      this.tail = node;
    }

    this.length++;
    return node;
  }

  insertAfter(existingNode, value) {
    const node = new Node(value);

    // Connect the new node to the rest of the list first,
    // so nothing after existingNode gets lost.
    node.next = existingNode.next;
    existingNode.next = node;

    if (this.tail === existingNode) {
      this.tail = node;
    }

    this.length++;
    return node;
  }

  find(value) {
    let current = this.head;

    while (current !== null) {
      if (current.value === value) {
        return current;
      }
      current = current.next;
    }

    return null;
  }

  remove(value) {
    if (this.head === null) {
      return false;
    }

    if (this.head.value === value) {
      this.head = this.head.next;

      if (this.head === null) {
        this.tail = null;
      }

      this.length--;
      return true;
    }

    let previous = this.head;

    while (previous.next !== null) {
      if (previous.next.value === value) {
        const removed = previous.next;
        previous.next = removed.next;

        if (removed === this.tail) {
          this.tail = previous;
        }

        this.length--;
        return true;
      }
      previous = previous.next;
    }

    return false;
  }

  toString() {
    const values = [];
    let current = this.head;

    while (current !== null) {
      values.push(current.value);
      current = current.next;
    }

    values.push("null");
    return values.join(" -> ");
  }
}
```

Each method lines up with one of the steps we walked through earlier.

`addFirst` is Dev joining at the front. We point the new node's `next` at the current head, and then we make the new node the head. If the list was empty before this, the new node is also the last node, so we set `tail` to it as well.

`addLast` is Gwen joining at the end. If the list is empty, the new node becomes both the head and the tail. Otherwise, we go straight to the tail (no walking needed, thanks to Remy's second clipboard entry), point its `next` at the new node, and make the new node the tail.

`insertAfter` is Lena joining after Marcus. It takes a node we already have and a value to insert after it. The two lines in the middle are the two changes from Step 3, in the safe order: first `node.next = existingNode.next`, and only then `existingNode.next = node`. If we swapped those two lines, `node.next` would end up pointing at `node` itself. Tomás and Gwen would be cut off, just like in the previous section, and the list would loop back on itself forever the next time we tried to walk it. If we insert after the current tail, the new node becomes the tail.

`find` is the walk. We start at the head and follow `next` until we find a matching value or run into `null`. It returns the node itself rather than the value, because a node is what `insertAfter` needs.

`remove` is Marcus leaving for tacos. If the value is at the head, we move the head forward by one, which is the happy special case. Otherwise, we walk with a variable called `previous` and peek at `previous.next` each time. The reason we look one node ahead is that when we find the node to remove, we need to change the `next` of the node *before* it, and `previous` is exactly that node. If we happen to remove the tail, the node before it becomes the new tail.

`toString` walks the list and builds a string like `Dev -> Priya -> null`, which makes it easy for us to see what's going on.

### Trying it out

Let's replay Remy's evening in code. Paste both classes into your browser's console (or any JavaScript file), and then run the following:

```javascript
const waitlist = new LinkedList();

waitlist.addLast("Priya");
waitlist.addLast("Marcus");
waitlist.addLast("Tomás");
console.log(waitlist.toString());

waitlist.addFirst("Dev");
waitlist.addLast("Gwen");

const marcus = waitlist.find("Marcus");
waitlist.insertAfter(marcus, "Lena");
console.log(waitlist.toString());

waitlist.remove("Marcus");
console.log(waitlist.toString());
console.log(waitlist.length);
```

You should see four lines in the console. The first is `Priya -> Marcus -> Tomás -> null`. The second, after Dev, Gwen, and Lena arrive, is `Dev -> Priya -> Marcus -> Lena -> Tomás -> Gwen -> null`. The third, after Marcus leaves, is `Dev -> Priya -> Lena -> Tomás -> Gwen -> null`, which is the same line we took a mental snapshot of earlier. The last line is the length, `5`.

Next, try calling `waitlist.remove("Dev")` and logging the list again. Dev was the head, so this is the happy special case. The head moves forward to Priya, the line becomes `Priya -> Lena -> Tomás -> Gwen -> null`, and the length drops to `4`.

## How fast is it?

Now that we've felt where linked lists are quick and where they are slow, we can put some formal labels on it. The usual way to describe this is with Big-O notation. When we say an operation is **O(1)**, we mean it takes the same amount of work no matter how many items there are, like Dev joining at the front. When we say an operation is **O(n)**, we mean the work grows along with the number of items, like Remy walking the line to find Marcus.

Here's how our linked list (with both a head and a tail) compares to a regular array:

| Operation | Array | Linked list |
| --- | --- | --- |
| Read the item at a position | O(1) | O(n) |
| Add to the front | O(n) | O(1) |
| Add to the end | O(1) most of the time | O(1) |
| Insert in the middle | O(n) | O(1) once we have the node before it, O(n) to find it |
| Remove from the front | O(n) | O(1) |
| Remove from the end | O(1) | O(n) |
| Find a value | O(n) | O(n) |

A few rows are worth a closer look.

Inserting in the middle is O(1) only if we already have our hands on the node before the spot. If we have to search for that node first, the search is O(n), and that's usually what we end up paying. Linked lists shine in situations where our code naturally holds on to a node, like a pointer to "the song that's playing right now," so the walk never has to happen.

Removing from the end is O(n) for our linked list, even though we keep track of the tail. Do you know why? To remove Gwen, we have to update the node before her (Tomás), and Gwen doesn't know who's before her. So we're back to walking from the head. We'll see a fix for this in the next section.

There's also a cost that doesn't show up in the table at all. In practice, arrays are often faster than linked lists, even for some operations where the Big-O says otherwise. One reason is memory. Every node carries an extra `next` reference along with its value, and each node is a separate object for JavaScript to allocate and eventually clean up. The bigger reason is how processors read memory. Processors are very VERY good at reading items that sit next to each other, which is what an array's continuous block of memory gives them. A linked list makes the processor hop around to scattered addresses, and each hop can be slow. JavaScript engines also put a ridiculous amount of work into making arrays fast.

So basically, a linked list wins when we do lots of adding and removing at the front, or in the middle at spots we already have a reference to. For most everyday "store a bunch of things and loop over them" work in JavaScript, a plain array is still the better pick.

## A few variations

The linked list we built is called a **singly linked list**, because each node has a single reference to the node after it. Some variations of it come up often enough that they're worth knowing about.

### Doubly linked lists

What if every guest in Remy's lobby remembered two names: the guest after them and the guest before them? Then removing Marcus wouldn't require a walk from the head. Remy could ask Marcus directly who's before him and who's after him, and connect those two guests to each other. Removing from the end becomes O(1) too, because Gwen knows Tomás is before her.

Each node in this version has a `next` reference and a `previous` reference:

[Diagram: the list Dev, Priya, Lena, Tomás, Gwen drawn as boxes with three sections each: a left "previous" section, a middle value, and a right "next" section. Arrows go right from each node to the next one, and a second set of arrows in a different color go left from each node to the one before it. Dev's previous points to null and Gwen's next points to null. Head points at Dev, tail points at Gwen. Alt: a doubly linked list where every node points to both its next and previous neighbor.]

This is a **doubly linked list**. The tradeoff is that every node stores one more reference, and every add or remove has more references to update (and more chances to get the order wrong).

### Circular linked lists

In a circular linked list, the last node doesn't point to `null`. It points back to the head instead:

[Diagram: the five nodes Dev, Priya, Lena, Tomás, and Gwen arranged in a circle. Each arrow points to the next node clockwise, and Gwen's arrow curves back to Dev. A "head" label points at Dev. Alt: a circular linked list where the last node, Gwen, points back to the first node, Dev.]

This is handy when we want to cycle through items over and over, like taking turns in a game. The one thing to watch out for is our traversal loop. Since there's no `null` at the end, a loop that waits for `null` will run forever, so we have to stop when we get back to the node we started from.

## Where linked lists show up

Linked lists don't usually show up as a feature we can point at in an app. They mostly show up inside other data structures, where our code relies on them to add and remove items without moving everything else around.

### Queues

Remy's waitlist is a queue: new guests join at the back, and the guest at the front gets seated first. If we build a queue with a JavaScript array, we'd add with `push` and remove with `shift`. The trouble is that `shift` has to slide every remaining item forward by one, which is the chair-shuffling problem all over again. A linked list with a head and a tail does both jobs in O(1). We add with `addLast`, and we remove from the head:

[Diagram: the waitlist linked list Dev to Priya to Lena to Tomás to Gwen. A label "seat next (remove here)" points at the head, Dev. A label "join here (add here)" points at the tail, Gwen. Alt: a queue built from a linked list, removing from the head and adding at the tail.]

### LRU caches

A cache that throws away its least recently used item when it gets full (aka an LRU cache) is commonly built from a doubly linked list and a `Map` working together. The doubly linked list keeps the items in order from most recently used to least recently used. The `Map` lets us jump straight to any item's node by its key. When an item gets used, we unhook its node and move it to the front, which takes O(1) because the node knows its neighbors on both sides. When the cache is full, we remove the node at the tail:

[Diagram: on the left, a Map with keys "a," "b," "c," and "d," each with an arrow pointing to a node on the right. On the right, a doubly linked list of four nodes labeled c, a, d, b from left to right, with "most recently used" over the head (c) and "least recently used, evict next" over the tail (b). Alt: an LRU cache made from a Map that points into a doubly linked list ordered by how recently each item was used.]

### Hash table buckets

When two keys in a hash table land in the same slot, one common fix is to have that slot hold a small linked list of every entry that landed there. This approach is called chaining. Adding a new entry to a slot is a quick `addFirst`, and looking up a key means walking that one short list:

[Diagram: a vertical column of six numbered hash table slots, 0 through 5. Slots 1 and 4 are empty. Slot 2 points to a single node "cat." Slot 3 points to a linked list of three nodes, "dog" to "owl" to "yak" to null. Slots 0 and 5 each point to one node. Alt: a hash table where colliding entries in the same slot are stored as a linked list.]

In all three cases, the linked list's job is the same one it had at Remy's restaurant. It lets the system add and remove items at known spots without shuffling everything else around.

## Conclusion

We started with an array and a wall of numbered chairs, where finding anyone was instant, but letting someone cut to the front meant everybody had to get up and move. A linked list flips that tradeoff around. Each node remembers only the node after it, and we hold on to the head (and, with one small upgrade, the tail). Adding or removing at the front is a matter of changing a reference or two, and nobody else in the line has to move.

The price is that we lose the numbered chairs. To get to the fifth guest, we have to ask the first four. That's why reading by position and searching are O(n), and why removing from the end of a singly linked list is slower than you'd expect. On top of that, real hardware likes arrays, so a linked list has to earn its place by doing a lot of inserting and removing at spots our code already has a reference to.

When that's the situation, like a queue, an LRU cache, or the buckets inside a hash table, a linked list is a great fit. When it isn't, an array is usually the better choice, and that's perfectly OK. The doubly linked list we peeked at earlier is where a lot of the interesting real-world uses live, and building one out fully (along with the stacks and queues that sit on top of it) is something we'll do in a future tutorial!
