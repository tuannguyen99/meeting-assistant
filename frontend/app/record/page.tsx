import AudioRecorder from "@/components/AudioRecorder";

export default function RecordPage() {
    return (
        <div className="container mx-auto py-10">
            <h1 className="text-3xl font-bold text-center mb-8">Record Meeting</h1>
            <AudioRecorder />
        </div>
    );
}
