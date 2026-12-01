//
//  NotificationSessionInfo+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias NotificationSessionInfoCoreDataPropertiesSet = NSSet

extension NotificationSessionInfo {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<NotificationSessionInfo> {
        return NSFetchRequest<NotificationSessionInfo>(entityName: "NotificationSessionInfo")
    }

    @NSManaged public var customerID: String?
    @NSManaged public var deviceID: String?
    @NSManaged public var identifier: String?
    @NSManaged public var originatedHere: Bool

}

extension NotificationSessionInfo : Identifiable {

}
