"use client";

import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Plus, Settings, FileText } from "lucide-react";
import Link from "next/link";
import { useEffect, useState } from "react";
import axios from "axios";

interface MeetingMinute {
  id: str;
  date: str;
  attendees: string[];
  discussion: string;
}

export default function Dashboard() {
  const [minutes, setMinutes] = useState<MeetingMinute[]>([]);

  useEffect(() => {
    const fetchMinutes = async () => {
      try {
        const res = await axios.get("http://localhost:8000/api/minutes/");
        setMinutes(res.data);
      } catch (err) {
        console.error("Failed to fetch minutes", err);
      }
    };
    fetchMinutes();
  }, []);

  return (
    <div className="container mx-auto py-10 px-4">
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-4xl font-bold">Meeting Assistant</h1>
        <div className="flex gap-4">
          <Link href="/config">
            <Button variant="outline">
              <Settings className="mr-2 h-4 w-4" /> Settings
            </Button>
          </Link>
          <Link href="/record">
            <Button>
              <Plus className="mr-2 h-4 w-4" /> New Meeting
            </Button>
          </Link>
        </div>
      </div>

      <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
        {minutes.length === 0 ? (
          <div className="col-span-full text-center text-muted-foreground py-10">
            No meetings recorded yet. Start a new meeting to get started.
          </div>
        ) : (
          minutes.map((minute) => (
            <Card key={minute.id} className="hover:shadow-lg transition-shadow">
              <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                <CardTitle className="text-sm font-medium">
                  {minute.date}
                </CardTitle>
                <FileText className="h-4 w-4 text-muted-foreground" />
              </CardHeader>
              <CardContent>
                <div className="text-2xl font-bold mb-2">Meeting Notes</div>
                <p className="text-xs text-muted-foreground line-clamp-3">
                  {minute.discussion}
                </p>
                <Link href={`/minutes/${minute.id}`}>
                  <Button variant="link" className="px-0 mt-4">
                    View Details
                  </Button>
                </Link>
              </CardContent>
            </Card>
          ))
        )}
      </div>
    </div>
  );
}
