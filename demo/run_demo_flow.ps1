param(
  [string]$BaseUrl = "http://localhost:8000/api/v1"
)

$ErrorActionPreference = "Stop"
$timings = @{}

function Measure-Step {
  param(
    [string]$Name,
    [scriptblock]$Action
  )
  $sw = [System.Diagnostics.Stopwatch]::StartNew()
  $result = & $Action
  $sw.Stop()
  $timings[$Name] = [math]::Round($sw.Elapsed.TotalSeconds, 2)
  return $result
}

function Invoke-Api {
  param(
    [string]$Method,
    [string]$Path,
    [hashtable]$Headers,
    [object]$Body = $null
  )

  $uri = "$BaseUrl$Path"
  if ($null -eq $Body) {
    return Invoke-RestMethod -Method $Method -Uri $uri -Headers $Headers
  }

  $json = $Body | ConvertTo-Json -Depth 12
  return Invoke-RestMethod -Method $Method -Uri $uri -Headers $Headers -ContentType "application/json" -Body $json
}

Write-Host "1) Creating demo workspace..."
$workspace = Measure-Step -Name "create_workspace" -Action {
  Invoke-Api -Method "POST" -Path "/workspaces" -Headers @{} -Body @{
    name = "ContentForge Demo Script Workspace"
    industry = "Food & Beverage"
    timezone = "America/Bogota"
    owner_name = "Demo Operator"
  }
}
$workspaceId = $workspace.id
$headers = @{ "X-Workspace-Id" = $workspaceId }

Write-Host "2) Upserting brand profile..."
Measure-Step -Name "upsert_brand_profile" -Action {
  $null = Invoke-Api -Method "PUT" -Path "/workspaces/$workspaceId/brand-profile" -Headers $headers -Body @{
    brand_voice = "Friendly and direct"
    target_audience = "Office workers in Cali"
    value_proposition = "Healthy lunch combos with fast pickup"
    dos = @("Lead with pain point", "Use one CTA")
    donts = @("No exaggerated claims")
    compliance_rules = @("No medical claims")
  }
}

Write-Host "3) Creating campaign brief..."
$brief = Measure-Step -Name "create_campaign_brief" -Action {
  Invoke-Api -Method "POST" -Path "/workspaces/$workspaceId/campaign-briefs" -Headers $headers -Body @{
    title = "Demo Week Brief"
    goal = "Increase weekday lunch orders"
    audience = "Office workers in downtown Cali"
    offer = "2x1 lunch combo"
    tone = "Friendly"
    cta = "Order before 1PM"
    constraints = @{ supports_local_pickup = $true }
    status = "active"
  }
}

Write-Host "4) Creating content plan..."
$today = Get-Date
$weekStart = $today.AddDays(-[int]$today.DayOfWeek + 1)
if ($today.DayOfWeek -eq "Sunday") { $weekStart = $today.AddDays(-6) }
$weekStartStr = $weekStart.ToString("yyyy-MM-dd")

$planRun = Measure-Step -Name "create_content_plan" -Action {
  Invoke-Api -Method "POST" -Path "/workspaces/$workspaceId/content-plans" -Headers $headers -Body @{
    campaign_brief_id = $brief.id
    week_start = $weekStartStr
    targets = @("ig_reel", "ig_post", "fb_post")
    execution_mode = "human_production_guide"
  }
}

$plan = Measure-Step -Name "fetch_content_plan" -Action {
  Invoke-Api -Method "GET" -Path "/workspaces/$workspaceId/content-plans/$($planRun.content_plan_id)" -Headers $headers
}
$items = @($plan.content_items)

Measure-Step -Name "normalize_items_for_demo" -Action {
  foreach ($item in $items) {
    if ($item.target_platform -eq "ig_reel") {
      $null = Invoke-Api -Method "PATCH" -Path "/workspaces/$workspaceId/content-items/$($item.id)" -Headers $headers -Body @{
        format_spec = @{
          target_platform = "ig_reel"
          dimensions = "1080x1920"
          duration_seconds = 24
          structure = @("hook", "problem", "solution", "cta")
        }
        caption_draft = "No time for lunch? Get a healthy 2x1 combo before 1PM."
        storyboard = @{
          frames = @(
            @{ index = 1; time = "0-3"; visual = "Office clock"; text = "No time for lunch?" },
            @{ index = 2; time = "3-8"; visual = "Fresh combo"; text = "2x1 healthy combo" },
            @{ index = 3; time = "8-15"; visual = "Pickup counter"; text = "Ready fast in Cali" },
            @{ index = 4; time = "15-24"; visual = "Customer eating"; text = "Order before 1PM" }
          )
        }
        hashtags = @("#Cali", "#LunchBreak", "#HealthyFood")
      }
    } elseif ($item.target_platform -eq "ig_post") {
      $null = Invoke-Api -Method "PATCH" -Path "/workspaces/$workspaceId/content-items/$($item.id)" -Headers $headers -Body @{
        format_spec = @{
          target_platform = "ig_post"
          dimensions = "1080x1350"
          content_type = "carousel"
          slides = 3
        }
        caption_draft = "Slide 1 pain, Slide 2 value, Slide 3 CTA before 1PM."
        storyboard = @{ slides = @("pain", "offer", "cta") }
        hashtags = @("#CaliFood", "#LunchPromo", "#OfficeLunch")
      }
    } else {
      $null = Invoke-Api -Method "PATCH" -Path "/workspaces/$workspaceId/content-items/$($item.id)" -Headers $headers -Body @{
        format_spec = @{
          target_platform = "fb_post"
          content_type = "image+text"
        }
        caption_draft = "Downtown Cali team: grab your 2x1 lunch combo today."
        storyboard = @{ notes = @("Use real meal photo", "Single clear CTA") }
        hashtags = @("#Cali", "#LunchDeal")
      }
    }
  }
}

Measure-Step -Name "submit_and_approve_items" -Action {
  foreach ($item in $items) {
    Write-Host "5) Submitting and approving item $($item.id) [$($item.target_platform)]..."
    $null = Invoke-Api -Method "POST" -Path "/workspaces/$workspaceId/content-items/$($item.id)/submit-review" -Headers $headers
    $null = Invoke-Api -Method "POST" -Path "/workspaces/$workspaceId/content-items/$($item.id)/approve" -Headers $headers
  }
}

$exports = Measure-Step -Name "export_items" -Action {
  $tempExports = @()
  foreach ($item in $items) {
    Write-Host "6) Exporting item $($item.id) [$($item.target_platform)]..."
    $export = Invoke-Api -Method "POST" -Path "/workspaces/$workspaceId/content-items/$($item.id)/exports" -Headers $headers -Body @{
      package_type = $item.target_platform
      execution_mode = $item.execution_mode
    }
    $tempExports += $export
  }
  return ,$tempExports
}

$reelItem = $items | Where-Object { $_.target_platform -eq "ig_reel" } | Select-Object -First 1
Measure-Step -Name "record_feedback" -Action {
  if ($null -ne $reelItem) {
    Write-Host "7) Recording feedback for IG Reel item..."
    $null = Invoke-Api -Method "POST" -Path "/workspaces/$workspaceId/content-items/$($reelItem.id)/feedback" -Headers $headers -Body @{
      human_rating = "ok"
      rating_reason = "hook needs stronger opening"
      platform_metrics = @{ reach = 1450; watch_time_seconds = 8.1 }
      improvement_notes = "first frame copy should be shorter"
    }
  }

  foreach ($item in ($items | Where-Object { $_.target_platform -ne "ig_reel" })) {
    $null = Invoke-Api -Method "POST" -Path "/workspaces/$workspaceId/content-items/$($item.id)/feedback" -Headers $headers -Body @{
      human_rating = "good"
      rating_reason = "clear value and CTA"
      platform_metrics = @{ reach = 1300 }
      improvement_notes = "keep same structure"
    }
  }
}

Write-Host "8) Building weekly optimization..."
$optimization = Measure-Step -Name "build_weekly_optimization" -Action {
  Invoke-Api -Method "POST" -Path "/workspaces/$workspaceId/feedback/weekly-optimization" -Headers $headers -Body @{
    min_feedback_items = 3
  }
}

Write-Host ""
Write-Host "Demo flow completed."
[PSCustomObject]@{
  workspace_id = $workspaceId
  campaign_brief_id = $brief.id
  content_plan_id = $planRun.content_plan_id
  exported_count = $exports.Count
  weekly_optimization_note_id = $optimization.knowledge_item_id
  timings = $timings
} | ConvertTo-Json -Depth 6
