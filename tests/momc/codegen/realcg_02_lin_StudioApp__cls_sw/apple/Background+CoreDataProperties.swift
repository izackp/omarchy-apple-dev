//
//  Background+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias BackgroundCoreDataPropertiesSet = NSSet

extension Background {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Background> {
        return NSFetchRequest<Background>(entityName: "Background")
    }

    @NSManaged public var backgroundCollectionId: String?
    @NSManaged public var createdAt: Date?
    @NSManaged public var identifier: String?
    @NSManaged public var imageUrl: String?
    @NSManaged public var updatedAt: Date?

}

extension Background : Identifiable {

}
