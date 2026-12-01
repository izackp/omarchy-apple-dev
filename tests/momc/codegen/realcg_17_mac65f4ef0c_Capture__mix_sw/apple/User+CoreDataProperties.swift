//
//  User+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData
import PhotoDayShared

public typealias UserCoreDataPropertiesSet = NSSet

extension User {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<User> {
        return NSFetchRequest<User>(entityName: "User")
    }

    @NSManaged public var accessToken: String?
    @NSManaged public var created_at: Date?
    @NSManaged public var email: String?
    @NSManaged public var firstName: String?
    @NSManaged public var hasLoggedInBefore: Bool
    @NSManaged public var identifier: String?
    @NSManaged public var isPhotoDay: Bool
    @NSManaged public var lastCheckedPolicies: Date?
    @NSManaged public var lastLogin: Date?
    @NSManaged public var lastName: String?
    @NSManaged public var leaderboardsEnabled: Bool
    @NSManaged public var phone: String?
    @NSManaged public var policiesAgreed: Bool
    @NSManaged public var policiesAgreedAt: Date?
    @NSManaged public var shippingEmail: String?
    @NSManaged public var shippingPhone: String?
    @NSManaged public var stripeId: String?
    @NSManaged public var studioId: String?
    @NSManaged public var studioName: String?
    @NSManaged public var test: Bool
    @NSManaged public var updated_at: Date?
    @NSManaged public var wantsSMSNotifications: Bool
    @NSManaged public var jobList: NSOrderedSet?

}

// MARK: Generated accessors for jobList
extension User {

    @objc(insertObject:inJobListAtIndex:)
    @NSManaged public func insertIntoJobList(_ value: JobCapture, at idx: Int)

    @objc(removeObjectFromJobListAtIndex:)
    @NSManaged public func removeFromJobList(at idx: Int)

    @objc(insertJobList:atIndexes:)
    @NSManaged public func insertIntoJobList(_ values: [JobCapture], at indexes: NSIndexSet)

    @objc(removeJobListAtIndexes:)
    @NSManaged public func removeFromJobList(at indexes: NSIndexSet)

    @objc(replaceObjectInJobListAtIndex:withObject:)
    @NSManaged public func replaceJobList(at idx: Int, with value: JobCapture)

    @objc(replaceJobListAtIndexes:withJobList:)
    @NSManaged public func replaceJobList(at indexes: NSIndexSet, with values: [JobCapture])

    @objc(addJobListObject:)
    @NSManaged public func addToJobList(_ value: JobCapture)

    @objc(removeJobListObject:)
    @NSManaged public func removeFromJobList(_ value: JobCapture)

    @objc(addJobList:)
    @NSManaged public func addToJobList(_ values: NSOrderedSet)

    @objc(removeJobList:)
    @NSManaged public func removeFromJobList(_ values: NSOrderedSet)

}

extension User : Identifiable {

}
