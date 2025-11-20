"use client";

import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import axios from "axios";
import { Download } from "lucide-react";

interface MeetingMinute {
    id: string;
    date: string;
    attendees: string[];
    discussion: string;
    action_items: string[];
    japanese_translation?: string;
}

export default function MinutesPage() {
    const params = useParams();
    const [minute, setMinute] = useState<MeetingMinute | null>(null);

    useEffect(() => {
        const fetchMinute = async () => {
            try {
                const res = await axios.get(`http://localhost:8000/api/minutes/${params.id}`);
                setMinute(res.data);
            } catch (err) {
                console.error("Failed to fetch minute", err);
            }
        };
        if (params.id) fetchMinute();
    }, [params.id]);

    const handleSaveLocal = () => {
        if (!minute) return;
        const content = `
Date: ${minute.date}
Attendees: ${minute.attendees.join(", ")}

Discussion:
${minute.discussion}

Action Items:
${minute.action_items.map(item => `- ${item}`).join("\n")}

Japanese Translation:
${minute.japanese_translation || "N/A"}
    `;

        const blob = new Blob([content], { type: "text/plain" });
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = `meeting_minutes_${minute.date}.txt`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
    };

    if (!minute) return <div className="text-center py-10">Loading...</div>;

    return (
        <div className="container mx-auto py-10 px-4 max-w-3xl">
            <div className="flex justify-between items-center mb-8">
                <h1 className="text-3xl font-bold">Meeting Minutes</h1>
                <Button onClick={handleSaveLocal} variant="outline">
                    <Download className="mr-2 h-4 w-4" /> Save to PC
                </Button>
            </div>

            <Card className="mb-6">
                <CardHeader>
                    <CardTitle>Details</CardTitle>
                </CardHeader>
                <CardContent className="space-y-4">
                    <div>
                        <span className="font-semibold">Date:</span> {minute.date}
                    </div>
                    <div>
                        <span className="font-semibold">Attendees:</span> {minute.attendees.join(", ")}
                    </div>
                </CardContent>
            </Card>

            <Card className="mb-6">
                <CardHeader>
                    <CardTitle>Discussion</CardTitle>
                </CardHeader>
                <CardContent>
                    <p className="whitespace-pre-wrap">{minute.discussion}</p>
                </CardContent>
            </Card>

            <Card className="mb-6">
                <CardHeader>
                    <CardTitle>Action Items</CardTitle>
                </CardHeader>
                <CardContent>
                    <ul className="list-disc pl-5">
                        {minute.action_items.map((item, i) => (
                            <li key={i}>{item}</li>
                        ))}
                    </ul>
                </CardContent>
            </Card>

            {minute.japanese_translation && (
                <Card>
                    <CardHeader>
                        <CardTitle>Japanese Translation</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <p className="whitespace-pre-wrap">{minute.japanese_translation}</p>
                    </CardContent>
                </Card>
            )}
        </div>
    );
}
