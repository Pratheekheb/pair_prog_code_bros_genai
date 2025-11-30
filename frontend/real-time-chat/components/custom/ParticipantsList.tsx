"use client";

import * as React from "react";
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import {
  Item,
  ItemContent,
  ItemDescription,
  ItemGroup,
  ItemMedia,
  ItemSeparator,
  ItemTitle,
} from "@/components/ui/item";

interface Props {
  players: {
    id: string;
    name?: string;
  }[];
  typingUser: string | null;
}

export function ParticipantList({ players, typingUser }: Props) {
  return (
    <div className="flex w-full max-w-md flex-col gap-6">
      <ItemGroup>
        {players.map((person, index) => (
          <React.Fragment key={person.id}>
            <Item>
              <ItemMedia>
                <Avatar>
                  <AvatarImage
                    src={`https://api.dicebear.com/7.x/initials/svg?seed=${person.name ||
                      person.id}`}
                    className="grayscale"
                  />
                  <AvatarFallback>
                    {person.name?.charAt(0) || "? "}
                  </AvatarFallback>
                </Avatar>
              </ItemMedia>

              <ItemContent className="gap-1">
                <ItemTitle>{person.name || person.id}</ItemTitle>

                {/* TYPING INDICATOR */}
                <ItemDescription>
                  {typingUser === person.id ? "typing..." : ""}
                </ItemDescription>
              </ItemContent>
            </Item>

            {index !== players.length - 1 && <ItemSeparator />}
          </React.Fragment>
        ))}
      </ItemGroup>
    </div>
  );
}
