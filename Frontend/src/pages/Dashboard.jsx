import MainLayout from "../components/layout/MainLayout";
import Card from "../components/common/Card";

export default function Dashboard() {
  return (
    <MainLayout>

     <div className="grid grid-cols-1 md:grid-cols-2 gap-6">

    <Card
        title="Create Simulation"
        description="Configure plasma parameters and launch a new nuclear fusion simulation."
        path="/create-simulation"
    />

    <Card
        title="Simulation History"
        description="View and manage all previously executed simulations."
        path="/history"
    />

    <Card
        title="Profile"
        description="Manage your account details and personal information."
        path="/profile"
    />

    <Card
        title="AI Prediction"
        description="Machine learning predictions and optimization recommendations."
        disabled={true}
    />

</div>

    </MainLayout>
  );
}