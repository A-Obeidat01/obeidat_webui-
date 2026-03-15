<script>
import { onMount } from "svelte";

let license = null;

async function loadLicenseStatus() {
    const res = await fetch("http://localhost:8080/api/v1/license-status", {
        credentials: "include"
    });

    if (res.ok) {
        license = await res.json();
    }
}

onMount(() => {
    loadLicenseStatus();
});
</script>

<h1 class="text-2xl font-bold mb-4">License Status</h1>

{#if license}

<table class="min-w-full border border-gray-300">

<thead>
<tr class="bg-gray-100">
<th class="border p-2">Field</th>
<th class="border p-2">Value</th>
</tr>
</thead>

<tbody>

<tr>
<td class="border p-2 font-semibold">License Name</td>
<td class="border p-2">{license.license_name}</td>
</tr>

<tr>
<td class="border p-2 font-semibold">Max Users</td>
<td class="border p-2">{license.max_users}</td>
</tr>

<tr>
<td class="border p-2 font-semibold">Current Users</td>
<td class="border p-2">{license.current_users}</td>
</tr>

<tr>
<td class="border p-2 font-semibold">Status</td>

<td class="border p-2">

{#if license.status === "active"}

<span class="px-3 py-1 text-sm font-semibold rounded-full bg-green-100 text-green-700">
Active
</span>

{:else}

<span class="px-3 py-1 text-sm font-semibold rounded-full bg-red-100 text-red-700">
Limit Reached
</span>

{/if}

</td>
</tr>
</tbody>

</table>

{/if}