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


public typealias UserCoreDataPropertiesSet = NSSet

extension User {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<User> {
        return NSFetchRequest<User>(entityName: "User")
    }

    @NSManaged public var accessToken: String?
    @NSManaged public var created_at: Date?
    @NSManaged public var email: String?
    @NSManaged public var enabledCredits: Bool
    @NSManaged public var enabledOrders: Bool
    @NSManaged public var enabledPD100s: Bool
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
    @NSManaged public var updated_at: Date?
    @NSManaged public var intercomJwt: String?
    @NSManaged public var userHash: String?
    @NSManaged public var wantsSMSNotifications: Bool
    @NSManaged public var studioList: NSSet?

}

// MARK: Generated accessors for studioList
extension User {

    @objc(addStudioListObject:)
    @NSManaged public func addToStudioList(_ value: Studio)

    @objc(removeStudioListObject:)
    @NSManaged public func removeFromStudioList(_ value: Studio)

    @objc(addStudioList:)
    @NSManaged public func addToStudioList(_ values: NSSet)

    @objc(removeStudioList:)
    @NSManaged public func removeFromStudioList(_ values: NSSet)

}

extension User : Identifiable {

}
