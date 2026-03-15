<script>
	import { onMount } from "svelte";

	let logs = [];

	async function loadLogs() {
		const res = await fetch("http://localhost:8080/api/v1/audit-logs", {
			credentials: "include"
		});

		if (res.ok) {
			logs = await res.json();
		}
	}

	onMount(() => {
		loadLogs();
	});

	function formatTime(timestamp) {
		const date = new Date(timestamp * 1000);

		const formattedDate = date.toLocaleDateString("en-GB");

		const formattedTime = date.toLocaleTimeString("en-US", {
			hour: "2-digit",
			minute: "2-digit",
			hour12: true
		});

		return `${formattedDate} | ${formattedTime}`;
	}
</script>

<h1 class="text-2xl font-bold mb-6">Audit Logs</h1>

<table class="min-w-full border border-gray-200 rounded-lg overflow-hidden">
	<thead class="bg-gray-100 text-gray-700">
		<tr>
			<th class="border p-3 text-left">Event</th>
			<th class="border p-3 text-left">User</th>
			<th class="border p-3 text-left">Email</th>
			<th class="border p-3 text-left">Details</th>
			<th class="border p-3 text-left">Time</th>
		</tr>
	</thead>

	<tbody>
		{#each logs as log}
			<tr class="hover:bg-gray-50">
				<td class="border p-3">
					{#if log.event_type === "USER_SIGNUP"}
						<span class="inline-flex items-center rounded-full bg-green-50 text-green-600 px-4 py-1.5 text-sm font-semibold border border-green-100">
							User Signup
						</span>

					{:else if log.event_type === "LICENSE_LIMIT_REACHED"}
						<span class="inline-flex items-center rounded-full bg-red-50 text-red-600 px-4 py-1.5 text-sm font-semibold border border-red-100">
							Limit Reached
						</span>

					{:else}
						<span class="inline-flex items-center rounded-full bg-gray-50 text-gray-600 px-4 py-1.5 text-sm font-semibold border border-gray-200">
							{log.event_type}
						</span>
					{/if}
				</td>

				<td class="border p-3">{log.user_name}</td>

				<td class="border p-3">{log.user_email}</td>

				<td class="border p-3">{log.details}</td>

				<td class="border p-3 whitespace-nowrap text-gray-700">
					{formatTime(log.created_at)}
				</td>
			</tr>
		{/each}
	</tbody>
</table>