---
date: 2026-11-12
source: AI DevCon talk on context engineering and memory, Lamis Mukta (Member of Technical Staff, Applied AI, Anthropic)
type: full transcript, verbatim speech-to-text as shared by Srikanth (pasted twice on 2026-11-12; both copies identical, 2,733 words)
notes: docs/market/2026-11-12-ai-devcon-context-engineering-lamis-mukta.md
note: Verbatim, not corrected. Speech-to-text writes the speaker's name as "Lammis"; the correct name is Lamis Mukta. The agenda promises a final section on continual learning and "a paradigm called dreaming"; the transcript ends after the production-results section without it.
---

# AI DevCon — Lamis Mukta, Anthropic: context engineering and memory (full transcript)

**Lamis Mukta:** Hey everyone, um, great to see you all today, and hope you're all having a wonderful day so far here at AI DevCon. I certainly am. I hope that your context windows are not too full and you have a bit of space for a little bit more information about context.

By way of introduction, my name is Lammis, I'm a member of technical staff at Anthropic. I work on our applied AI team, and this is a team which sits between research, product, and go-to-market, so we do a mixture of working on internal projects as well as directly with customers who are building agents at the frontier.

Me specifically, I work with startups and founders, many of whom I'm sure are in this room today, and I think I have the best seat in the house because these are the users that are constantly pushing us right up against the boundary of what is possible with models and products today, and as such, uh, we just get to, like, ride the exponential together. One thing that constantly comes up, as I'm sure you're all aware, is what it really takes to take the raw model intelligence that we

have today and translate that into durable, scalable, useful products. And one of the main levers that we have in order to do this is context engineering, which will be the focus of my talk today. So, on this journey, I want to quickly do a recap of where context engineering has gone in the past year.

It's a space that's completely blown up. And through that, we'll kind of distill the primitives that have proven to be really useful, some stuff that has been a little bit less useful.

Secondly, we'll talk about what the state of the art is for memory management today. And thirdly, and, and in particular with that, we'll talk about not just what nice theoretical principles are, but what it takes to actually build these systems in production.

And then finally, we'll talk about where this will go on the path to continual learning, and in particular, touching on a paradigm called dreaming.

So, we've said this before, and models, we release new models all the time, they are more and more intelligent, but when it comes to actually deploying these models in your agents, in your environments, in your organization, the intelligence alone is not going to compound because they need this context that helps them perform the specific tasks that you need them to. In particular, a lot of this context is often kind of orthogonal to the model intelligence, right?

Like, the newest model, we've just released one, um, isn't gonna necessarily isn't gonna out of the box know exactly what it takes to succeed in your organization and with the tasks that you want them to. And so it's a really great investment to work on the context engineering part because this, uh, over time has the effect of multiplying the intelligence even as models get smarter.

So I'm sure you'll all be familiar with these problems. It's like agents not knowing their way around a codebase or knowing enough about your own user preferences.

Um, and then additionally, like, you don't have the effect where agents are better at the task the next time they perform it, so they, they might not learn from their mistakes, um, and as such, you don't have this, uh, continual learning effect. So just to recap, uh, where we've got so far on this journey of context engineering.

At Anthropic, we like to say, "Do the simple thing that works." And this is a timeline that's only really spanned the past year, and where we started was with these Claude MD files that we launched with Claude Code.

And what we learned from this was that it was kind of unreasonably effective. Like, this Markdown file that just gives the agent a couple of instructions about maybe your way around the codebase, the organization, um, your own user preferences, that injected into the beginning of the model's context at the beginning of a session was so good at steering it towards the things that mattered and helping it navigate and align its actions towards your preferences.

However, we also learned a couple of things about what doesn't work here. So when we're injecting this at the beginning, at the beginning of the session into context, we obviously start to run into problems where you get problems with context blow.

Like, what happens when this file with very important preferences gets very, very long? Um, how do I manage that over time?

And so we went back to the drawing board and thought about, like, ways that we could improve this. Separately though, what was true was that having just a very simple Markdown file, which is human-readable, which your agent can write to, which you can write to, is really, really effective.

So a second avenue that we investigated was these memory tools. And this is interesting because it leans into this idea of, okay, what happens if we let agents autonomously manage their own memory systems?

So we let them decide when they read, when they write, um, and when they update memories. And this is all happening in-band, which means that it's within the context of a session.

So during a session, a agent is thinking about, like, what might be interesting to pull from memory, what might be interesting to write to memory. So autonomy proves to work really well in this case.

Um, and over time, we've kind of developed that into systems where we're even less opinionated about what these tools need to look like, and I'll touch on that in a second. So the next, uh, the next stop on this journey was skills, which I'm sure you've heard a bunch about today.

And what this solves is this problem of the, like, ever-growing context. So we have this really clever idea of, um, progressive disclosure.

The way I like to think about it is, um, actually, first, on skill, what skills are good at? It's processes where you have, like, a procedural workflow.

So something where you have an opinion about how the process works end to end that you want the agent to follow. Um, and what's very clever is that the agent only looks at this front matter a couple of sentences at the top of the file before loading the skill, but you can still load as much detail as you want into the main body of the file.

So you're able to, at the same time, have very deep levels of detail whilst not overloading the model's context. And the way I like to think about it is as if I had a bookshelf in my room, and every time someone talks to me, um, I can kind of scan and look at my list of books and see if any of the titles might be relevant to the conversation and kind of pick that off the shelf and read it when I need to.

So for example, if someone walked up to me and started speaking to me in French and I noticed I have a French dictionary, I could pull that out and it would give me context kind of loaded during the conversation that would help me, um, without me having paid attention in, like, seven years of French classes at school and having that all loaded into my context already. So this was a really, really great innovation.

But one bottleneck potentially with it is that it's still kind of driven by humans and agents together. So you're still, even if you're using your agents to write the skills with you, you're still being quite opinionated about, like, what things need skills.

So that takes me to the final step on this path, which is what we perceive to be state of art for memory systems today. And what we have done, and yeah, what we think is best practice, is modeling these memory systems just as file systems.

So this kind of aggregates a couple of the learnings from this path. So file systems are great, you can just fill them up with Markdown.

Um, agents are actually just very good at using normal file system tools like Bash and Grep, so just let them search over the file system rather than being opinionated about the specific tools that they should use to read and write to memory. Um, and then, yeah, that, that search kind of mirrors this idea of progressive disclosure.

You can index these memory systems really well so that agents can intelligently search over them. And that's where we have kind of got to so far.

So just to recap the key learnings from that format, Markdown is great, um, for reading memories, you know, allow the memories to grow large, but give agents tools to quickly index and search for what's relevant. And finally, like, give agents autonomy when they're writing to memories.

And if you were to go out and build this system, it would work really well. You would have the feeling of continual learning because your agents would get better at the individual, um, whatever individual tasks you're doing.

However, as with everything, this very neat idea runs into some problems when you try and scale it to production. So we have an idea we have a concept for theoretically what works, and when we then think about scaling these to production in environments where we have many agents collaborating at the same time, where they run over very long periods of time, um, and where potentially these, like, codebases get really complicated, all manner of problems start to arise, and we've seen these in production time and time again.

So one, a couple things just to, like, yeah, spark your imagination. Think about multiple agents trying to write to a memory file at the same time.

How do you manage that? Think about one agent running into a problem and deciding to, like, write to the organizational wide context which every other agent is currently reading from.

Like, if something was incorrect there, that would scale to all of your agents and be pretty disastrous. Um, and think about when you have humans and agents collaborating on, on memory context together, like, how do you keep track of what's going on?

The final problem is that memories can go stale, of course. Something that was relevant in the past, uh, might not be relevant today, or maybe it was written incorrectly, or even maliciously injected by someone trying to, uh, prompt inject your agents to write bad things to memory.

So you have to have a lot of guardrails in place to make sure that these nice autonomous memory systems actually work in production. And so I'm going to talk through a couple of key principles that we use when designing memory systems in production to make sure that we do get to use all of those nice effects that we've talked that we've spoken about.

So the very first thing is versioning. So when you're designing any kind of memory system, you need to be able to store versions to keep track of what's going on, to allow you to roll back should you need to if a new update isn't particularly good.

Um, additionally, you probably want to think about, like, what context was this update based on? So which agent session, which transcript resulted in me wanting to make this update?

Um, and additionally, like, you might want to track, like, who did it, which agent, which human, et cetera, et cetera. So this is really important.

The second thing is concurrency. So we've talked about, okay, what happens when I deploy thousands of agents all working off the same memory system?

And the solution that we've adopted here is to have this hashing system. So when an agent decides that it wants to write an update to a memory, it takes a hash, it then drafts its edit, and then before it writes the update, it takes another hash.

If those two things do not match, then the agent cannot write it because it means that some update was made in the meantime. And in order to handle that, the agent repulls a memory, drafts its new update, and then tries to commit this again.

So these are the kinds of just engineering practices that allow you to scale multiple agent architectures, um, scale memory to these kinds of architectures.

Another couple key principles. So permissioning is really important.

When you have large memory bases, you probably have a mixture of top-level organizational wide knowledge. It might be, like, your key, uh, like, what your organization is trying to achieve or key principles about the codebase which you've really carefully curated all the way down to the level of, like, a scratchpad for an agent where it writes down its working memory and it's very, like, individualized.

And all the way in between, you can have things for specific organizations or cross-sections. And so it's really important that you have guardrails when it comes to permissioning, uh, these memories.

So, like I said, you wouldn't want one agent to just decide that it should update the organization wide context, probably. You might want that as read-only.

However, for its own scratchpad, you would want it to have write access. Um, and yeah, yeah, that's, that's permissioning.

Um, the final thing, which is kind of peripheral but still really important when you design memory systems, is portability. So, like I mentioned before, your curation of your memory systems is going to be so important, like, throughout the future.

This is really, really important organization, user, or, like, work, task-specific context. And so it's likely that if you're putting a lot of effort into curating this, you want it to be accessible across potentially multiple product surfaces, um, and access-accessible by multiple systems.

So designing it in a way with a clean API in which it's portable and you can access it is really important. And so when you put all these things together, we have the kind of learnings we have from allowing agents to creatively manage their memory and then these production-level guardrails that allow them to, like, reasonably use all of those principles in practice.

And when you do this, you get very effective results. So just sharing here a couple of learnings from what we've seen deploying these large-scale memory systems in production.

And for example, we see you get better accuracy. So you have this effect where the second time the agent does the task, it actually does it better with higher results because it's noted all of those memories about what went wrong.

Secondly, that then has second-order effects on the speed and latency—sorry, speed and cost of your agents running because they're then spending fewer tokens. They can more easily one-shot these tasks because they actually know what they're doing.

And you'll see that across all sorts of different processes, um, agents are just able to do the task better and faster. Finally, having this process where your agents are starting to autonomously write their own memories frees up capacity and context for you as product developers potentially to focus on product wins while you know that the agents are doing this kind of self-learning, continual learning loop in the background.

And yeah, once that infrastructure is set up really well, this, this works very symbiotically.
