//
//  Album+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData
import Other

public typealias AlbumCoreDataPropertiesSet = NSSet

extension Album {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Album> {
        return NSFetchRequest<Album>(entityName: "Album")
    }

    @NSManaged public var URL: URL?
    @NSManaged public var owner1: Data?
    @NSManaged public var x5: NSSet?

}

// MARK: Generated accessors for x5
extension Album {

    @objc(addX5Object:)
    @NSManaged public func addToX5(_ value: Node)

    @objc(removeX5Object:)
    @NSManaged public func removeFromX5(_ value: Node)

    @objc(addX5:)
    @NSManaged public func addToX5(_ values: NSSet)

    @objc(removeX5:)
    @NSManaged public func removeFromX5(_ values: NSSet)

}

extension Album : Identifiable {

}
